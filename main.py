import tkinter as tk
from tkinter import ttk, messagebox
from datetime import datetime, timedelta
import threading
import time
import os
import platform

try:
    import winsound
except ImportError:
    winsound = None


class AlarmClockApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Alarm Clock")
        self.root.geometry("420x350")
        self.root.resizable(False, False)

        self.alarm_time = None
        self.alarm_active = False
        self.ringing = False
        self.stop_ringing = False

        self.tones = {
            "Default Beep": "default",
            "Tone 1": "tone1",
            "Tone 2": "tone2",
            "Tone 3": "tone3"
        }

        self.build_ui()
        self.update_clock()
        self.start_alarm_checker()

    def build_ui(self):
        title = tk.Label(
            self.root,
            text="Python Alarm Clock",
            font=("Arial", 18, "bold")
        )
        title.pack(pady=10)

        self.clock_label = tk.Label(
            self.root,
            text="",
            font=("Arial", 16),
            fg="blue"
        )
        self.clock_label.pack(pady=5)

        frame = tk.Frame(self.root)
        frame.pack(pady=15)

        tk.Label(frame, text="Hour (24h):").grid(row=0, column=0, padx=5, pady=5, sticky="e")
        self.hour_var = tk.StringVar(value="07")
        self.hour_combo = ttk.Combobox(
            frame,
            textvariable=self.hour_var,
            values=[f"{i:02d}" for i in range(24)],
            width=10,
            state="readonly"
        )
        self.hour_combo.grid(row=0, column=1, padx=5, pady=5)

        tk.Label(frame, text="Minute:").grid(row=1, column=0, padx=5, pady=5, sticky="e")
        self.minute_var = tk.StringVar(value="00")
        self.minute_combo = ttk.Combobox(
            frame,
            textvariable=self.minute_var,
            values=[f"{i:02d}" for i in range(60)],
            width=10,
            state="readonly"
        )
        self.minute_combo.grid(row=1, column=1, padx=5, pady=5)

        tk.Label(frame, text="Tone:").grid(row=2, column=0, padx=5, pady=5, sticky="e")
        self.tone_var = tk.StringVar(value="Default Beep")
        self.tone_combo = ttk.Combobox(
            frame,
            textvariable=self.tone_var,
            values=list(self.tones.keys()),
            width=18,
            state="readonly"
        )
        self.tone_combo.grid(row=2, column=1, padx=5, pady=5)

        btn_frame = tk.Frame(self.root)
        btn_frame.pack(pady=15)

        set_btn = tk.Button(btn_frame, text="Set Alarm", width=12, command=self.set_alarm)
        set_btn.grid(row=0, column=0, padx=5, pady=5)

        cancel_btn = tk.Button(btn_frame, text="Cancel Alarm", width=12, command=self.cancel_alarm)
        cancel_btn.grid(row=0, column=1, padx=5, pady=5)

        snooze_btn = tk.Button(btn_frame, text="Snooze 5 Min", width=12, command=self.snooze_alarm)
        snooze_btn.grid(row=1, column=0, padx=5, pady=5)

        stop_btn = tk.Button(btn_frame, text="Stop Alarm", width=12, command=self.stop_alarm)
        stop_btn.grid(row=1, column=1, padx=5, pady=5)

        self.status_label = tk.Label(
            self.root,
            text="No alarm set.",
            font=("Arial", 11),
            fg="green"
        )
        self.status_label.pack(pady=10)

    def update_clock(self):
        now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        self.clock_label.config(text=f"Current Time: {now}")
        self.root.after(1000, self.update_clock)

    def set_alarm(self):
        hour = self.hour_var.get()
        minute = self.minute_var.get()

        try:
            now = datetime.now()
            alarm = now.replace(hour=int(hour), minute=int(minute), second=0, microsecond=0)

            if alarm <= now:
                alarm += timedelta(days=1)

            self.alarm_time = alarm
            self.alarm_active = True
            self.ringing = False
            self.stop_ringing = False

            self.status_label.config(
                text=f"Alarm set for {self.alarm_time.strftime('%Y-%m-%d %H:%M')}",
                fg="green"
            )
            messagebox.showinfo("Alarm Set", f"Alarm has been set for {self.alarm_time.strftime('%H:%M')}")
        except ValueError:
            messagebox.showerror("Invalid Input", "Please select a valid time.")

    def cancel_alarm(self):
        self.alarm_active = False
        self.alarm_time = None
        self.stop_ringing = True
        self.ringing = False
        self.status_label.config(text="Alarm cancelled.", fg="red")
        messagebox.showinfo("Cancelled", "Alarm has been cancelled.")

    def snooze_alarm(self):
        if self.ringing:
            self.stop_ringing = True
            self.ringing = False
            self.alarm_time = datetime.now() + timedelta(minutes=5)
            self.alarm_active = True
            self.status_label.config(

