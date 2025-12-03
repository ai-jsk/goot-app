try:
    from PyQt6.QtWidgets import QApplication
    print("PyQt6 imported successfully")
except ImportError as e:
    print(f"Import failed: {e}")
except Exception as e:
    print(f"Error: {e}")
