import tkinter as tk
from datetime import datetime
import urllib.request
import json
import threading
import subprocess
import sys
import os

class WelcomeScreen:
    def __init__(self, root):
        self.root = root
        self.root.title("Galactic Defense Interface")
        self.root.geometry("1300x800")
        self.root.configure(bg="#07070c")

        self.city = "New York"

        self.canvas = tk.Canvas(root, bg="#07070c", highlightthickness=0)
        self.canvas.pack(fill="both", expand=True)
        self.decor = []

        # Header
        tk.Label(root, text="GALACTIC DEFENSE FORCE", font=("Times New Roman", 15, "bold"),
                 fg="#c9a84c", bg="#07070c").place(relx=0.5, rely=0.07, anchor="center")

        # Greeting
        self.greeting_label = tk.Label(root, text="", font=("Times New Roman", 48, "bold"),
                                       fg="#e8e6e3", bg="#07070c")
        self.greeting_label.place(relx=0.5, rely=0.18, anchor="center")

        tk.Label(root, text="Welcome back, Operative", font=("Times New Roman", 18),
                 fg="#a89b6a", bg="#07070c").place(relx=0.5, rely=0.27, anchor="center")

        # Time
        self.time_label = tk.Label(root, text="", font=("Times New Roman", 15),
                                   fg="#6d7a8c", bg="#07070c")
        self.time_label.place(relx=0.5, rely=0.34, anchor="center")

        # Weather
        self.temp_label = tk.Label(root, text="Loading weather...", font=("Times New Roman", 15),
                                   fg="#8a9bb0", bg="#07070c")
        self.temp_label.place(relx=0.5, rely=0.41, anchor="center")

        self.location_label = tk.Label(root, text="", font=("Times New Roman", 12),
                                       fg="#5a6a7a", bg="#07070c")
        self.location_label.place(relx=0.5, rely=0.46, anchor="center")

        # Seatbelt warning
        tk.Label(root, text="SAFETY FIRST  •  BUCKLE YOUR SEATBELT",
                 font=("Times New Roman", 15, "bold"),
                 fg="#ffaa33", bg="#07070c").place(relx=0.5, rely=0.54, anchor="center")

        # ===== THREE BUTTONS =====
        btn_frame = tk.Frame(root, bg="#07070c")
        btn_frame.place(relx=0.5, rely=0.68, anchor="center")

        btn_style = {
            "font": ("Times New Roman", 13, "bold"),
            "bg": "#1a120a",
            "fg": "#c9a84c",
            "relief": "flat",
            "padx": 22,
            "pady": 10,
            "cursor": "hand2"
        }

        tk.Button(btn_frame, text="FUEL", command=self.open_fuel, **btn_style).pack(side="left", padx=14)
        tk.Button(btn_frame, text="WEATHER", command=self.open_weather, **btn_style).pack(side="left", padx=14)
        tk.Button(btn_frame, text="MUSIC", command=self.open_music, **btn_style).pack(side="left", padx=14)

        # Footer
        tk.Label(root, text="AUTHORIZED PERSONNEL ONLY   •   DUTY ETERNAL   •   SYSTEMS NOMINAL",
                 font=("Times New Roman", 11),
                 fg="#4a4535", bg="#07070c").place(relx=0.5, rely=0.91, anchor="center")

        self.canvas.bind("<Configure>", self.draw_decorations)
        self.update_greeting()
        self.update_time()
        self.refresh_weather()

    def draw_seal(self, cx, cy, scale=1.0):
        gold = "#d4af37"
        blue = "#00bfff"
        dark_blue = "#0f2a44"
        light = "#f0f0f0"
        s = scale

        left_wing = [
            cx - 20*s, cy - 8*s, cx - 60*s, cy - 40*s, cx - 120*s, cy - 48*s,
            cx - 155*s, cy - 30*s, cx - 140*s, cy - 8*s, cx - 95*s, cy + 6*s,
            cx - 50*s, cy + 14*s, cx - 20*s, cy + 7*s
        ]
        right_wing = [
            cx + 20*s, cy - 8*s, cx + 60*s, cy - 40*s, cx + 120*s, cy - 48*s,
            cx + 155*s, cy - 30*s, cx + 140*s, cy - 8*s, cx + 95*s, cy + 6*s,
            cx + 50*s, cy + 14*s, cx + 20*s, cy + 7*s
        ]
        self.decor.append(self.canvas.create_polygon(left_wing, fill=gold, outline=""))
        self.decor.append(self.canvas.create_polygon(right_wing, fill=gold, outline=""))

        r = 42 * s
        self.decor.append(self.canvas.create_oval(cx-r, cy-r, cx+r, cy+r, outline=gold, width=3))
        self.decor.append(self.canvas.create_oval(cx-r+7, cy-r+7, cx+r-7, cy+r-7, outline=blue, width=1))
        self.decor.append(self.canvas.create_oval(cx-r+13, cy-r+13, cx+r-13, cy+r-13, fill="#0a121c", outline=""))

        pr = 19 * s
        self.decor.append(self.canvas.create_oval(cx-pr, cy-pr, cx+pr, cy+pr, fill=dark_blue, outline=blue, width=2))
        self.decor.append(self.canvas.create_oval(cx-pr-8, cy-5, cx+pr+8, cy+5, outline="#8899aa", width=1))

        self.decor.append(self.canvas.create_line(cx, cy - 38*s, cx, cy + 36*s, fill=light, width=2))
        self.decor.append(self.canvas.create_line(cx - 14*s, cy - 15*s, cx + 14*s, cy - 15*s, fill=gold, width=3))
        self.decor.append(self.canvas.create_oval(cx-6*s, cy+30*s, cx+6*s, cy+41*s, fill=gold, outline=""))

        for dx, dy in [(-28, -28), (28, -28), (-29, 24), (29, 24)]:
            self.decor.append(self.canvas.create_text(cx + dx*s, cy + dy*s, text="★", fill=gold,
                                                      font=("Times New Roman", int(10*s), "bold")))

    def draw_decorations(self, event=None):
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

        if w > 1100:
            seal_y = h // 2 + 20
            self.draw_seal(180, seal_y, scale=0.95)
            self.draw_seal(w - 180, seal_y, scale=0.95)

    def launch_script(self, filename):
        folder = os.path.dirname(os.path.abspath(__file__))
        path = os.path.join(folder, filename)
        if os.path.exists(path):
            subprocess.Popen([sys.executable, path])
        else:
            print(f"Could not find {filename}")

    def open_fuel(self):
        self.launch_script("Fuel.py")

    def open_weather(self):
        self.launch_script("Weather.py")

    def open_music(self):
        self.launch_script("Music.py")

    def update_greeting(self):
        hour = datetime.now().hour
        if 5 <= hour < 12:
            text = "GOOD MORNING"
        elif 12 <= hour < 17:
            text = "GOOD AFTERNOON"
        else:
            text = "GOOD EVENING"
        self.greeting_label.config(text=text)
        self.root.after(60000, self.update_greeting)

    def update_time(self):
        self.time_label.config(text=datetime.now().strftime("%A, %B %d  •  %I:%M %p"))
        self.root.after(1000, self.update_time)

    def refresh_weather(self):
        threading.Thread(target=self.fetch_weather, daemon=True).start()

    def fetch_weather(self):
        try:
            with urllib.request.urlopen(
                f"https://geocoding-api.open-meteo.com/v1/search?name={self.city.replace(' ', '+')}&count=1",
                timeout=8) as r:
                geo = json.loads(r.read().decode())

            if "results" not in geo:
                return

            lat = geo["results"][0]["latitude"]
            lon = geo["results"][0]["longitude"]
            name = geo["results"][0]["name"]
            country = geo["results"][0].get("country", "")

            with urllib.request.urlopen(
                f"https://api.open-meteo.com/v1/forecast?latitude={lat}&longitude={lon}&current=temperature_2m,weather_code&temperature_unit=fahrenheit",
                timeout=8) as r:
                data = json.loads(r.read().decode())

            temp = round(data["current"]["temperature_2m"])
            code = data["current"]["weather_code"]

            conditions = {
                0: "Clear", 1: "Mainly Clear", 2: "Partly Cloudy", 3: "Overcast",
                61: "Light Rain", 63: "Rain", 65: "Heavy Rain", 71: "Snow", 95: "Thunderstorm"
            }
            condition = conditions.get(code, "Unknown")

            self.root.after(0, lambda: self.temp_label.config(
                text=f"Temperature: {temp}°F   |   Condition: {condition}"))
            self.root.after(0, lambda: self.location_label.config(text=f"{name}, {country}"))
        except Exception:
            self.root.after(0, lambda: self.temp_label.config(text="Unable to fetch weather"))

if __name__ == "__main__":
    root = tk.Tk()
    app = WelcomeScreen(root)
    root.mainloop()