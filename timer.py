import tkinter as tk
from tkinter import messagebox
import time

class PomodoroTimer:
    def __init__(self, root):
        self.root = root
        self.root.title("Focus Timer")
        self.root.geometry("300x200")
        
        # Configuration (in seconds)
        self.work_time = 25 * 60 
        self.break_time = 20
        
        self.label = tk.Label(root, text="Get to work!", font=("Helvetica", 18))
        self.label.pack(pady=20)
        
        self.timer_display = tk.Label(root, text="", font=("Helvetica", 40, "bold"))
        self.timer_display.pack(pady=10)
        
        self.start_work_cycle()

    def format_time(self, seconds):
        mins, secs = divmod(seconds, 60)
        return f"{mins:02d}:{secs:02d}"

    def start_work_cycle(self):
        self.root.attributes("-topmost", False)  # Normal window mode
        self.root.configure(bg="white")
        self.label.config(text="Focus Time", bg="white")
        self.countdown(self.work_time, self.start_break_cycle)

    def start_break_cycle(self):
        # Force window to the front
        self.root.attributes("-topmost", True)
        self.root.state('normal') # Un-minimize if it was hidden
        self.root.configure(bg="#ffcccb") # Light red for break
        
        self.label.config(text="TAKE A 20s BREAK!", bg="#ffcccb")
        self.countdown(self.break_time, self.start_work_cycle)

    def countdown(self, remaining, callback):
        if remaining >= 0:
            self.timer_display.config(text=self.format_time(remaining))
            # Schedule the next second
            self.root.after(1000, self.countdown, remaining - 1, callback)
        else:
            callback()

if __name__ == "__main__":
    root = tk.Tk()
    app = PomodoroTimer(root)
    root.mainloop()