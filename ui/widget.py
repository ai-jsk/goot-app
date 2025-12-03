import json
import os
import sys
from PyQt6.QtWidgets import QWidget, QVBoxLayout, QLabel, QHBoxLayout, QPushButton, QMenu, QSystemTrayIcon, QApplication
from PyQt6.QtCore import Qt, QTimer, QPoint
from PyQt6.QtGui import QAction, QCursor, QIcon

from event_manager import EventManager
from ui.add_dialog import AddEventDialog

# Get absolute path to resource, works for dev and for PyInstaller

def resource_path(relative_path):
    """ Get absolute path to resource, works for dev and for PyInstaller """
    base_path = getattr(sys, '_MEIPASS', os.path.dirname(os.path.abspath(__file__)))
    return os.path.join(base_path, relative_path)

CONFIG_FILE = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "data/config.json")

class DesktopWidget(QWidget):
    def __init__(self):
        super().__init__()
        self.event_manager = EventManager()
        self.current_page = 0
        self.items_per_page = 3
        
        # Load Icon
        self.app_icon = QIcon(resource_path("icon.png"))
        self.setWindowIcon(self.app_icon)
        
        self.init_ui()
        self.load_config()
        self.setup_timer()
        
        # Dragging variables
        self.old_pos = None

    def init_ui(self):
        self.setWindowFlags(Qt.WindowType.FramelessWindowHint | Qt.WindowType.Tool)
        self.setAttribute(Qt.WidgetAttribute.WA_TranslucentBackground)
        self.setFixedSize(185, 120)  # Reduced height to match tighter spacing
        
        # Create a container widget with background
        container = QWidget(self)
        container.setObjectName("MainWidget")
        container.setGeometry(0, 0, 185, 120)
        
        # Load Stylesheet
        with open(resource_path("styles.qss"), "r") as f:
            self.setStyleSheet(f.read())

        # Layout on container
        self.main_layout = QVBoxLayout(container)
        self.main_layout.setContentsMargins(10, 5, 10, 5)  # Reduce top/bottom margins
        self.main_layout.setSpacing(0)  # No spacing in main layout
        
        # Event Container (no header)
        self.event_container = QVBoxLayout()
        self.event_container.setSpacing(0)  # No spacing between items
        self.main_layout.addLayout(self.event_container)
        
        self.update_display()
        self.setup_tray()

    def setup_tray(self):
        self.tray_icon = QSystemTrayIcon(self)
        self.tray_icon.setIcon(self.app_icon)
        
        tray_menu = QMenu()
        
        show_action = QAction("Show", self)
        show_action.triggered.connect(self.show)
        tray_menu.addAction(show_action)
        
        quit_action = QAction("Quit", self)
        quit_action.triggered.connect(QApplication.instance().quit)
        tray_menu.addAction(quit_action)
        
        self.tray_icon.setContextMenu(tray_menu)
        self.tray_icon.activated.connect(self.on_tray_activated)
        self.tray_icon.show()

    def on_tray_activated(self, reason):
        if reason == QSystemTrayIcon.ActivationReason.Trigger:
            if self.isVisible():
                self.hide()
            else:
                self.show()

    def setup_timer(self):
        self.timer = QTimer(self)
        self.timer.timeout.connect(self.next_page)
        # Default 10s if not set
        interval = getattr(self, 'flip_interval', 10) * 1000
        self.timer.start(interval)

    def update_display(self):
        # Clear current items
        while self.event_container.count():
            child = self.event_container.takeAt(0)
            if child.widget():
                child.widget().deleteLater()

        events = self.event_manager.get_sorted_events()
        if not events:
            lbl = QLabel("No events")
            lbl.setObjectName("EventName") # Style it
            self.event_container.addWidget(lbl)
            return

        # Use configured items_per_page
        items_per_page = getattr(self, 'items_per_page', 3)

        total_pages = (len(events) + items_per_page - 1) // items_per_page
        if self.current_page >= total_pages:
            self.current_page = 0
            
        start_idx = self.current_page * items_per_page
        page_items = events[start_idx : start_idx + items_per_page]
        
        for event in page_items:
            # Wrap in a widget to ensure clean deletion
            row_widget = QWidget()
            row_layout = QHBoxLayout(row_widget)
            row_layout.setContentsMargins(0, 0, 0, 0)  # No margins
            
            # Name and date on same line
            name_date_text = f"{event['name']} {event['date']}"
            name_lbl = QLabel(name_date_text)
            name_lbl.setObjectName("EventName")
            
            row_layout.addWidget(name_lbl)
            row_layout.addStretch()
            
            # Right side: days remaining with color coding
            days = event['days_remaining']
            days_text = f"{days} 天" if days >= 0 else f"{abs(days)} 天前"
            days_lbl = QLabel(days_text)
            
            # Color coding based on days remaining
            if days > 30:
                days_lbl.setStyleSheet("color: #00FF00; font-size: 12px;")  # Green
            elif days > 7:
                days_lbl.setStyleSheet("color: #FFD700; font-size: 12px;")  # Yellow/Gold
            else:
                days_lbl.setStyleSheet("color: #FF4444; font-size: 12px;")  # Red
            
            row_layout.addWidget(days_lbl)
            
            self.event_container.addWidget(row_widget)

    def next_page(self):
        items_per_page = getattr(self, 'items_per_page', 3)
        events = self.event_manager.get_sorted_events()
        if len(events) <= items_per_page:
            return
            
        self.current_page += 1
        total_pages = (len(events) + items_per_page - 1) // items_per_page
        if self.current_page >= total_pages:
            self.current_page = 0
        self.update_display()

    def open_add_dialog(self):
        dialog = AddEventDialog(self)
        if dialog.exec():
            name, date = dialog.get_data()
            if name and date:
                self.event_manager.add_event(name, date)
                self.update_display()

    def reload_config(self):
        """Reload events and config from files"""
        # Reload events
        self.event_manager.load_events()
        
        # Reload config
        self.load_config()
        
        # Restart timer with new interval
        if hasattr(self, 'timer'):
            self.timer.stop()
            self.setup_timer()
        
        # Update display
        self.current_page = 0
        self.update_display()

    # --- Dragging Logic ---
    def mousePressEvent(self, event):
        if event.button() == Qt.MouseButton.LeftButton:
            self.old_pos = event.globalPosition().toPoint()

    def mouseMoveEvent(self, event):
        if self.old_pos:
            delta = event.globalPosition().toPoint() - self.old_pos
            self.move(self.pos() + delta)
            self.old_pos = event.globalPosition().toPoint()

    def mouseReleaseEvent(self, event):
        self.old_pos = None
        self.save_config()

    # --- Context Menu (Always on Top) ---
    def contextMenuEvent(self, event):
        menu = QMenu(self)
        
        # Show Tools submenu
        tools_menu = QMenu("Show Tools", self)
        
        refresh_action = QAction("Refresh", self)
        refresh_action.triggered.connect(self.reload_config)
        tools_menu.addAction(refresh_action)
        
        add_action = QAction("Add Event", self)
        add_action.triggered.connect(self.open_add_dialog)
        tools_menu.addAction(add_action)
        
        tools_menu.addSeparator()
        
        hide_action = QAction("Hide", self)
        hide_action.triggered.connect(self.hide)
        tools_menu.addAction(hide_action)
        
        menu.addMenu(tools_menu)
        menu.addSeparator()
        
        top_action = QAction("Always on Top", self)
        top_action.setCheckable(True)
        top_action.setChecked(bool(self.windowFlags() & Qt.WindowType.WindowStaysOnTopHint))
        top_action.triggered.connect(self.toggle_always_on_top)
        menu.addAction(top_action)
        
        quit_action = QAction("Quit", self)
        quit_action.triggered.connect(QApplication.instance().quit)
        menu.addAction(quit_action)
        
        menu.exec(event.globalPos())

    def toggle_always_on_top(self, checked):
        if checked:
            self.setWindowFlags(self.windowFlags() | Qt.WindowType.WindowStaysOnTopHint)
        else:
            self.setWindowFlags(self.windowFlags() & ~Qt.WindowType.WindowStaysOnTopHint)
        self.show()
        self.save_config()

    # --- Config Management ---
    def load_config(self):
        self.items_per_page = 3
        self.flip_interval = 10
        
        if os.path.exists(CONFIG_FILE):
            try:
                with open(CONFIG_FILE, 'r') as f:
                    config = json.load(f)
                    
                # Restore position
                pos = config.get('window_position')
                if pos:
                    self.move(pos['x'], pos['y'])
                    
                # Restore Always on Top
                if config.get('always_on_top', False):
                    self.setWindowFlags(self.windowFlags() | Qt.WindowType.WindowStaysOnTopHint)
                    
                # Restore Display Settings
                self.items_per_page = config.get('items_per_page', 3)
                self.flip_interval = config.get('flip_interval', 10)
            except:
                pass

    def save_config(self):
        config = {
            'window_position': {'x': self.x(), 'y': self.y()},
            'always_on_top': bool(self.windowFlags() & Qt.WindowType.WindowStaysOnTopHint),
            'items_per_page': getattr(self, 'items_per_page', 3),
            'flip_interval': getattr(self, 'flip_interval', 10)
        }
        os.makedirs(os.path.dirname(CONFIG_FILE), exist_ok=True)
        with open(CONFIG_FILE, 'w') as f:
            json.dump(config, f)
