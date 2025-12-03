import sys
from PyQt6.QtWidgets import QApplication
from ui.widget import DesktopWidget

def main():
    app = QApplication(sys.argv)
    app.setQuitOnLastWindowClosed(False)
    
    # Ensure the application doesn't quit when the last window is closed 
    # (though in this case we want it to quit when the widget is closed, 
    # but for system tray apps usually we don't. Here we just show the widget).
    
    window = DesktopWidget()
    window.show()
    
    sys.exit(app.exec())

if __name__ == "__main__":
    main()
