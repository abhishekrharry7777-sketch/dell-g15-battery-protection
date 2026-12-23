import tkinter as tk
from tkinter import messagebox
import psutil

LOW_THRESHOLD = 40
HIGH_THRESHOLD = 75
POLL_SECONDS = 5

BG = "#0b1220"
CARD = "#121e30"
ALT = "#1a2a40"
FG = "#f3f6fb"
MUTED = "#a8b6c9"
GREEN = "#35d39a"
RED = "#ff626e"
AMBER = "#ffc857"
BLUE = "#65a9ff"


class BatteryProtectionApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Dell G15 | Battery Protection")
        self.root.geometry("600x470")
        self.root.minsize(520, 420)
        self.root.configure(bg=BG)
        self.root.protocol("WM_DELETE_WINDOW", self.confirm_exit)
        self.root.bind_all("<Control-Alt-q>", lambda event: self.confirm_exit())
        self.root.bind_all("<Control-Alt-Q>", lambda event: self.confirm_exit())
        self.root.bind_all("<Escape>", lambda event: self.confirm_exit())
        self.overlay_active = False
        self.exit_dialog_open = False
        self.build_dashboard()
        self.refresh_battery()

    def build_dashboard(self):
        outer = tk.Frame(self.root, bg=BG, padx=24, pady=20)
        outer.pack(fill="both", expand=True)
        header = tk.Frame(outer, bg=BG)
        header.pack(fill="x")
        tk.Label(header, text="DELL G15", bg=BG, fg=FG,
                 font=("Segoe UI", 19, "bold")).pack(side="left")
        tk.Label(header, text="SMART BATTERY PROTECTION", bg=BG, fg=MUTED,
                 font=("Segoe UI", 9, "bold")).pack(side="right", pady=9)

        card = tk.Frame(outer, bg=CARD, padx=22, pady=18,
                        highlightthickness=1, highlightbackground="#263951")
        card.pack(fill="both", expand=True, pady=(18, 12))
        top = tk.Frame(card, bg=CARD)
        top.pack(fill="x")
        self.battery_canvas = tk.Canvas(top, width=110, height=86,
                                        bg=CARD, highlightthickness=0)
        self.battery_canvas.pack(side="left", padx=(0, 16))
        right = tk.Frame(top, bg=CARD)
        right.pack(side="left", fill="x", expand=True)
        tk.Label(right, text="CURRENT BATTERY", bg=CARD, fg=MUTED,
                 font=("Segoe UI", 9, "bold")).pack(anchor="w")
        self.percent_label = tk.Label(right, text="--%", bg=CARD, fg=FG,
                                      font=("Segoe UI", 34, "bold"))
        self.percent_label.pack(anchor="w")
        self.state_label = tk.Label(right, text="Reading battery status...",
                                    bg=CARD, fg=MUTED, font=("Segoe UI", 11))
        self.state_label.pack(anchor="w")

        tk.Frame(card, bg="#293a50", height=1).pack(fill="x", pady=18)
        tk.Label(card, text="PROTECTION SETTINGS", bg=CARD, fg=MUTED,
                 font=("Segoe UI", 9, "bold")).pack(anchor="w")
        settings = tk.Frame(card, bg=CARD)
        settings.pack(fill="x", pady=(10, 12))
        self.setting(settings, "LOW BATTERY ALERT", f"{LOW_THRESHOLD}%", RED).pack(
            side="left", expand=True, fill="x", padx=(0, 6))
        self.setting(settings, "CHARGE REMINDER", f"{HIGH_THRESHOLD}%", AMBER).pack(
            side="left", expand=True, fill="x", padx=(6, 0))
        self.message_label = tk.Label(card, text="Monitoring battery and charger status.",
                                      bg=ALT, fg=FG, font=("Segoe UI", 10),
                                      padx=12, pady=12, wraplength=480, justify="left")
        self.message_label.pack(fill="x", pady=(4, 10))
        footer = tk.Frame(outer, bg=BG)
        footer.pack(fill="x")
        tk.Label(footer, text="Checks every 5 seconds | Emergency exit: Ctrl + Alt + Q",
                 bg=BG, fg=MUTED, font=("Segoe UI", 8)).pack(side="left")
        tk.Button(footer, text="Emergency exit", command=self.confirm_exit,
                  bg="#263951", fg=FG, activebackground="#344b68",
                  activeforeground=FG, relief="flat", padx=12, pady=7,
                  font=("Segoe UI", 9, "bold"), cursor="hand2").pack(side="right")

    @staticmethod
    def setting(parent, title, value, color):
        frame = tk.Frame(parent, bg=ALT, padx=12, pady=10)
        tk.Label(frame, text=title, bg=ALT, fg=MUTED,
                 font=("Segoe UI", 8, "bold")).pack(anchor="w")
        tk.Label(frame, text=value, bg=ALT, fg=color,
                 font=("Segoe UI", 19, "bold")).pack(anchor="w")
        return frame

    def draw_battery(self, percent, plugged, color):
        canvas = self.battery_canvas
        canvas.delete("all")
        canvas.create_rectangle(12, 22, 91, 66, outline="#d9e4f2", width=3)
        canvas.create_rectangle(92, 34, 100, 54, fill="#d9e4f2", outline="#d9e4f2")
        width = max(0, min(74, int(74 * percent / 100)))
        if width:
            canvas.create_rectangle(16, 26, 16 + width, 62, fill=color, outline=color)
        canvas.create_text(51, 44, text=f"{percent}%", fill="white",
                           font=("Segoe UI", 11, "bold"))
        if plugged:
            canvas.create_text(54, 77, text="AC POWER", fill=GREEN,
                               font=("Segoe UI", 8, "bold"))

    def show_overlay(self, alert_type, percent):
        self.overlay_active = True
        self.root.deiconify()
        self.root.attributes("-fullscreen", True)
        self.root.attributes("-topmost", True)
        for child in self.root.winfo_children():
            child.destroy()

        if alert_type == "LOW":
            color = RED
            heading = "LOW BATTERY — CONNECT YOUR CHARGER"
            detail = f"Battery is at {percent}%. Connect the charger to dismiss this reminder."
        else:
            color = AMBER
            heading = "75% REACHED — DISCONNECT YOUR CHARGER"
            detail = f"Battery is at {percent}% while plugged in. Disconnect the charger to dismiss this reminder."

        frame = tk.Frame(self.root, bg=BG, padx=30, pady=30)
        frame.pack(fill="both", expand=True)
        tk.Label(frame, text="DELL G15  |  SMART BATTERY PROTECTION",
                 bg=BG, fg=MUTED, font=("Segoe UI", 13, "bold")).pack(pady=(35, 30))
        canvas = tk.Canvas(frame, width=180, height=120, bg=BG, highlightthickness=0)
        canvas.pack()
        canvas.create_rectangle(25, 35, 145, 95, outline="#e5edf7", width=4)
        canvas.create_rectangle(147, 52, 160, 78, fill="#e5edf7", outline="#e5edf7")
        width = int(112 * percent / 100)
        canvas.create_rectangle(31, 41, 31 + width, 89, fill=color, outline=color)
        canvas.create_text(85, 65, text=f"{percent}%", fill="white",
                           font=("Segoe UI", 20, "bold"))
        tk.Label(frame, text=heading, bg=BG, fg=color,
                 font=("Segoe UI", 25, "bold"), wraplength=1050,
                 justify="center").pack(pady=24)
        tk.Label(frame, text=detail, bg=BG, fg=FG, font=("Segoe UI", 16),
                 wraplength=950, justify="center").pack(pady=12)
        tk.Label(frame, text="Visual reminder only; this is not a Windows security lock.",
                 bg=BG, fg=MUTED, font=("Segoe UI", 10)).pack(pady=15)
        tk.Button(frame, text="Emergency exit  (Ctrl + Alt + Q)",
                  command=self.confirm_exit, bg="#263951", fg=FG,
                  activebackground="#344b68", activeforeground=FG,
                  relief="flat", padx=20, pady=12,
                  font=("Segoe UI", 12, "bold")).pack(pady=25)

    def restore_dashboard(self):
        if self.overlay_active:
            self.overlay_active = False
            for child in self.root.winfo_children():
                child.destroy()
            self.root.attributes("-fullscreen", False)
            self.root.attributes("-topmost", False)
            self.root.geometry("600x470")
            self.build_dashboard()

    def confirm_exit(self):
        if self.exit_dialog_open:
            return
        self.exit_dialog_open = True
        close_app = messagebox.askyesno(
            "Emergency exit",
            "Close battery monitoring? Alerts will stop until the app is started again.",
            parent=self.root)
        self.exit_dialog_open = False
        if close_app:
            self.root.destroy()

    def refresh_battery(self):
        try:
            battery = psutil.sensors_battery()
            if battery is None:
                self.restore_dashboard()
                self.state_label.config(text="Battery information unavailable", fg=AMBER)
                self.message_label.config(
                    text="Windows did not provide battery information. The app will retry.")
            else:
                percent = int(round(battery.percent))
                plugged = bool(battery.power_plugged)
                if not plugged and percent <= LOW_THRESHOLD:
                    self.show_overlay("LOW", percent)
                elif plugged and percent >= HIGH_THRESHOLD:
                    self.show_overlay("HIGH", percent)
                else:
                    self.restore_dashboard()
                    status_color = GREEN if plugged else BLUE
                    battery_color = RED if percent <= LOW_THRESHOLD else status_color
                    self.draw_battery(percent, plugged, battery_color)
                    self.percent_label.config(text=f"{percent}%", fg=status_color)
                    self.state_label.config(
                        text="Charger connected" if plugged else "Running on battery",
                        fg=status_color)
                    message = (
                        f"Charger connected. Disconnect reminder appears at {HIGH_THRESHOLD}%."
                        if plugged else
                        f"Running on battery. Connect reminder appears at {LOW_THRESHOLD}%."
                    )
                    self.message_label.config(text=message)
        except Exception as error:
            self.restore_dashboard()
            self.state_label.config(text="Battery monitor error", fg=RED)
            self.message_label.config(text=str(error))

        self.root.after(POLL_SECONDS * 1000, self.refresh_battery)


def main():
    root = tk.Tk()
    BatteryProtectionApp(root)
    root.mainloop()


if __name__ == "__main__":
    main()
