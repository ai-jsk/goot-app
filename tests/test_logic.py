import unittest
import os
import shutil
from datetime import datetime, timedelta
import sys
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from event_manager import EventManager

class TestEventManager(unittest.TestCase):
    def setUp(self):
        self.test_dir = "tests/data"
        os.makedirs(self.test_dir, exist_ok=True)
        self.data_file = os.path.join(self.test_dir, "test_events.json")
        self.manager = EventManager(self.data_file)

    def tearDown(self):
        if os.path.exists(self.test_dir):
            shutil.rmtree(self.test_dir)

    def test_add_and_load_event(self):
        self.manager.add_event("Test Event", "2026-01-01")
        self.assertEqual(len(self.manager.events), 1)
        self.assertEqual(self.manager.events[0]['name'], "Test Event")
        
        # Reload
        new_manager = EventManager(self.data_file)
        self.assertEqual(len(new_manager.events), 1)

    def test_sorting(self):
        today = datetime.now().date()
        future_10 = (today + timedelta(days=10)).strftime('%Y-%m-%d')
        future_5 = (today + timedelta(days=5)).strftime('%Y-%m-%d')
        past_5 = (today - timedelta(days=5)).strftime('%Y-%m-%d')

        self.manager.add_event("Future 10", future_10)
        self.manager.add_event("Future 5", future_5)
        self.manager.add_event("Past 5", past_5)

        sorted_events = self.manager.get_sorted_events()
        
        # Expected order: Past 5 (-5), Future 5 (5), Future 10 (10)
        self.assertEqual(sorted_events[0]['name'], "Past 5")
        self.assertEqual(sorted_events[1]['name'], "Future 5")
        self.assertEqual(sorted_events[2]['name'], "Future 10")
        
        self.assertEqual(sorted_events[0]['days_remaining'], -5)
        self.assertEqual(sorted_events[1]['days_remaining'], 5)

if __name__ == '__main__':
    unittest.main()
