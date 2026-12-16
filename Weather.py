import tkinter as tk
from tkinter import ttk
import random
from datetime import datetime, timedelta

class WeatherScreen:
    def __init__(self, root):
        self.root = root
        self.root.title("Galactic Defense Interface - Weather")
        self.root.geometry("1300x850")
        self.root.configure(bg="#07070c")

        self.canvas = tk.Canvas(root, bg="#07070c", highlightthickness=0)
        self.canvas.pack(fill="both", expand=True)
        self.decor = []

        # Header
        tk.Label(root, text="GALACTIC DEFENSE FORCE", font=("Times New Roman", 14, "bold"),
                 fg="#c9a84c", bg="#07070c").place(relx=0.5, rely=0.04, anchor="center")

        tk.Label(root, text="WEATHER SYSTEMS", font=("Times New Roman", 32, "bold"),
                 fg="#e8e6e3", bg="#07070c").place(relx=0.5, rely=0.10, anchor="center")

        # Current Temperature
        self.temp_label = tk.Label(root, text="", font=("Times New Roman", 42, "bold"),
                                   fg="#00bfff", bg="#07070c")
        self.temp_label.place(relx=0.5, rely=0.20, anchor="center")

        # Current Condition
        self.condition_label = tk.Label(root, text="", font=("Times New Roman", 18),
                                        fg="#c9a84c", bg="#07070c")
        self.condition_label.place(relx=0.5, rely=0.27, anchor="center")

        # Location
        self.location_label = tk.Label(root, text="New York, United States", font=("Times New Roman", 13),
                                       fg="#6d7a8c", bg="#07070c")
        self.location_label.place(relx=0.5, rely=0.32, anchor="center")

        # Precipitation Chance
        self.precip_label = tk.Label(root, text="", font=("Times New Roman", 15),
                                     fg="#8a9bb0", bg="#07070c")
        self.precip_label.place(relx=0.5, rely=0.38, anchor="center")

        # UV Index + Slider
        tk.Label(root, text="UV INDEX", font=("Times New Roman", 12, "bold"),
                 fg="#a89b6a", bg="#07070c").place(relx=0.5, rely=0.44, anchor="center")

        self.uv_label = tk.Label(root, text="", font=("Times New Roman", 14),
                                 fg="#e8e6e3", bg="#07070c")
        self.uv_label.place(relx=0.5, rely=0.48, anchor="center")

        style = ttk.Style()
        style.theme_use("default")
        style.configure("UV.Horizontal.TProgressbar",
                        troughcolor="#1a1a24",
                        background="#c9a84c",
                        thickness=14)

        self.uv_bar = ttk.Progressbar(root, style="UV.Horizontal.TProgressbar",
                                      orient="horizontal", length=300, mode="determinate", maximum=11)
        self.uv_bar.place(relx=0.5, rely=0.52, anchor="center")

        # Driving Condition
        self.driving_label = tk.Label(root, text="", font=("Times New Roman", 16, "bold"),
                                      fg="#00bfff", bg="#07070c")
        self.driving_label.place(relx=0.5, rely=0.59, anchor="center")

        # Weekly Forecast Title
        tk.Label(root, text="7-DAY FORECAST", font=("Times New Roman", 13, "bold"),
                 fg="#c9a84c", bg="#07070c").place(relx=0.5, rely=0.66, anchor="center")

        # Weekly row
        self.week_frame = tk.Frame(root, bg="#07070c")
        self.week_frame.place(relx=0.5, rely=0.74, anchor="center")

        # Buttons
        tk.Button(root, text="  REFRESH  ", font=("Times New Roman", 12),
                  bg="#1a1a24", fg="#8a9bb0", relief="flat", padx=14, pady=6,
                  command=self.update_weather).place(relx=0.40, rely=0.86, anchor="center")

        tk.Button(root, text="  RETURN  ", font=("Times New Roman", 12, "bold"),
                  bg="#1a120a", fg="#c9a84c", relief="flat", padx=14, pady=6,
                  command=self.root.destroy).place(relx=0.60, rely=0.86, anchor="center")

        # Footer
        tk.Label(root, text="AUTHORIZED PERSONNEL ONLY   •   DUTY ETERNAL   •   SYSTEMS NOMINAL",
                 font=("Times New Roman", 10), fg="#4a4535", bg="#07070c").place(relx=0.5, rely=0.94, anchor="center")

        self.canvas.bind("<Configure>", self.draw_lines)
        self.update_weather()

    def draw_lines(self, event=None):
        for item in self.decor:
            self.canvas.delete(item)
        self.decor.clear()
        w = self.canvas.winfo_width()
        h = self.canvas.winfo_height()
        m = 18
        self.decor.append(self.canvas.create_rectangle(m, 10, w-m, 14, fill="#c41e3a", outline=""))
        self.decor.append(self.canvas.create_rectangle(m+40, 20, w-m-40, 24, fill="#c9a84c", outline=""))
        self.decor.append(self.canvas.create_rectangle(m+80, 30, w-m-80, 34, fill="#00bfff", outline=""))
        self.decor.append(self.canvas.create_rectangle(m+80, h-34, w-m-80, h-30, fill="#00bfff", outline=""))
        self.decor.append(self.canvas.create_rectangle(m+40, h-24, w-m-40, h-20, fill="#c9a84c", outline=""))
        self.decor.append(self.canvas.create_rectangle(m, h-14, w-m, h-10, fill="#c41e3a", outline=""))

    def update_weather(self):
        # Simulated data (replace later with real API if wanted)
        temp = random.randint(38, 78)
        conditions = ["Clear", "Mainly Clear", "Partly Cloudy", "Overcast", "Light Rain", "Rain", "Snow"]
        condition = random.choice(conditions)
        precip = random.randint(0, 90)
        uv = random.randint(0, 10)

        # Driving condition logic
        if precip > 60 or condition in ["Rain", "Snow", "Light Rain"]:
            driving = "DRIVING CONDITION: POOR"
            drive_color = "#ff5555"
        elif precip > 30 or condition == "Overcast":
            driving = "DRIVING CONDITION: MODERATE"
            drive_color = "#c9a84c"
        else:
            driving = "DRIVING CONDITION: GOOD"
            drive_color = "#00ff88"

        self.temp_label.config(text=f"{temp}°F")
        self.condition_label.config(text=condition)
        self.precip_label.config(text=f"Precipitation Chance: {precip}%")
        self.uv_label.config(text=f"UV Index: {uv}")
        self.uv_bar["value"] = uv
        self.driving_label.config(text=driving, fg=drive_color)

        # Clear old weekly widgets
        for widget in self.week_frame.winfo_children():
            widget.destroy()

        # Weekly forecast row
        days = ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"]
        today = datetime.now()

        for i in range(7):
            day_name = (today + timedelta(days=i)).strftime("%a")
            day_temp = temp + random.randint(-8, 8)
            day_frame = tk.Frame(self.week_frame, bg="#0f0f14", padx=10, pady=6)
            day_frame.pack(side="left", padx=6)

            tk.Label(day_frame, text=day_name, font=("Times New Roman", 11, "bold"),
                     fg="#c9a84c", bg="#0f0f14").pack()
            tk.Label(day_frame, text=f"{day_temp}°", font=("Times New Roman", 14),
                     fg="#e8e6e3", bg="#0f0f14").pack()

if __name__ == "__main__":
    root = tk.Tk()
    app = WeatherScreen(root)
    root.mainloop()