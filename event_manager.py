import json
import os
import sys
from datetime import datetime

class EventManager:
    def __init__(self):
        # Get the current working directory (where the exe is located)
        if getattr(sys, 'frozen', False):
            # Running as bundled exe
            self.data_file = os.path.join(os.path.dirname(sys.executable), "data", "events.json")
        else:
            # Running as script
            self.data_file = os.path.join("data", "events.json")
        self.events = []
        self.load_events()

    def load_events(self):
        if not os.path.exists(self.data_file):
            self.events = []
            return

        try:
            with open(self.data_file, 'r', encoding='utf-8') as f:
                self.events = json.load(f)
        except (json.JSONDecodeError, IOError):
            self.events = []

    def save_events(self):
        # Ensure directory exists
        os.makedirs(os.path.dirname(self.data_file), exist_ok=True)
        try:
            with open(self.data_file, 'w', encoding='utf-8') as f:
                json.dump(self.events, f, ensure_ascii=False, indent=4)
        except IOError as e:
            print(f"Error saving events: {e}")

    def add_event(self, name, date_str):
        """
        Add a new event.
        date_str should be in 'YYYY-MM-DD' format.
        """
        self.events.append({
            "name": name,
            "date": date_str
        })
        self.save_events()

    def delete_event(self, index):
        if 0 <= index < len(self.events):
            del self.events[index]
            self.save_events()

    def get_sorted_events(self):
        """
        Returns a list of events sorted by days remaining.
        Events are decorated with 'days_remaining'.
        """
        today = datetime.now().date()
        processed_events = []

        for event in self.events:
            try:
                event_date = datetime.strptime(event['date'], '%Y-%m-%d').date()
                delta = (event_date - today).days
                
                # Create a copy to not modify the original storage structure in memory if not needed,
                # but here we just return a new dict with extra info
                processed_events.append({
                    "name": event['name'],
                    "date": event['date'],
                    "days_remaining": delta
                })
            except ValueError:
                continue # Skip invalid dates

        # Sort by days remaining
        # We might want to show past events at the bottom or filter them?
        # For now, let's sort by days_remaining ascending.
        # Events in the past will have negative days.
        processed_events.sort(key=lambda x: x['days_remaining'])
        
        return processed_events
