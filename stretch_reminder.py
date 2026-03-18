import time
import tkinter as tk
from tkinter import messagebox
import sys

# --- SETTINGS ---
# Set the time to wait in minutes
MINUTES_TO_WAIT = 30
# ----------------

def show_reminder():
    """
    Creates a popup message box to remind the user to stretch.
    """
    try:
        # Create a hidden root window for the messagebox
        root = tk.Tk()
        root.withdraw()
        
        # Ensure the popup appears on top of other windows
        root.attributes("-topmost", True)
        
        # Show the information dialog
        messagebox.showinfo("Stretch Reminder", "🏃 Time to stand up and stretch!")
        
        # Clean up the root window
        root.destroy()
    except Exception as e:
        print(f"Error displaying reminder: {e}")

def main():
    # Convert minutes to seconds
    INTERVAL = MINUTES_TO_WAIT * 60
    
    print("--- Stretch Reminder Started ---")
    print(f"I will wait for {MINUTES_TO_WAIT} minutes before showing the alert.")
    print("Press Ctrl+C to stop.")
    
    try:
        while True:
            # Wait for the next interval
            time.sleep(INTERVAL)
            show_reminder()
    except KeyboardInterrupt:
        print("\n--- Stretch Reminder Stopped. Stay healthy! ---")
        sys.exit(0)

if __name__ == "__main__":
    main()
