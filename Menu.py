import tkinter as tk
import subprocess
import sys
import os

class HomeScreen:
    def __init__(self, root):
        self.root = root
        self.root.title("Galactic Defense Interface - Home")
        self.root.geometry("1300x800")
        self.root.configure(bg="#07070c")

        self.canvas = tk.Canvas(root, bg="#07070c", highlightthickness=0)
        self.canvas.pack(fill="both", expand=True)
        self.decor = []

        # Header
        tk.Label(root, text="GALACTIC DEFENSE FORCE",
                 font=("Times New Roman", 15, "bold"),
                 fg="#c9a84c", bg="#07070c").place(relx=0.5, rely=0.08, anchor="center")

        tk.Label(root, text="COMMAND CENTER",
                 font=("Times New Roman", 42, "bold"),
                 fg="#e8e6e3", bg="#07070c").place(relx=0.5, rely=0.18, anchor="center")

        tk.Label(root, text="Select a system to access",
                 font=("Times New Roman", 16),
                 fg="#8a9bb0", bg="#07070c").place(relx=0.5, rely=0.27, anchor="center")

        # ========== BUTTON ROW ==========
        button_frame = tk.Frame(root, bg="#07070c")
        button_frame.place(relx=0.5, rely=0.48, anchor="center")

        btn_style = {
            "font": ("Times New Roman", 14, "bold"),
            "bg": "#1a120a",
            "fg": "#c9a84c",
            "relief": "flat",
            "padx": 28,
            "pady": 14,
            "cursor": "hand2"
        }

        tk.Button(button_frame, text="FUEL STATUS", command=self.open_fuel, **btn_style).pack(side="left", padx=18)
        tk.Button(button_frame, text="MUSIC", command=self.open_music, **btn_style).pack(side="left", padx=18)
        tk.Button(button_frame, text="WEATHER", command=self.open_weather, **btn_style).pack(side="left", padx=18)

        # Footer
        tk.Label(root, text="AUTHORIZED PERSONNEL ONLY   •   DUTY ETERNAL   •   SYSTEMS NOMINAL",
                 font=("Times New Roman", 11),
                 fg="#4a4535", bg="#07070c").place(relx=0.5, rely=0.90, anchor="center")

        self.canvas.bind("<Configure>", self.draw_lines)

    def draw_lines(self, event=None):
        for item in self.decor:
            self.canvas.delete(item)
        self.decor.clear()

        w = self.canvas.winfo_width()
        h = self.canvas.winfo_height()
        m = 20

        self.decor.append(self.canvas.create_rectangle(m, 12, w-m, 16, fill="#c41e3a", outline=""))
        self.decor.append(self.canvas.create_rectangle(m+45, 22, w-m-45, 26, fill="#c9a84c", outline=""))
        self.decor.append(self.canvas.create_rectangle(m+90, 32, w-m-90, 36, fill="#00bfff", outline=""))
        self.decor.append(self.canvas.create_rectangle(m+90, h-36, w-m-90, h-32, fill="#00bfff", outline=""))
        self.decor.append(self.canvas.create_rectangle(m+45, h-26, w-m-45, h-22, fill="#c9a84c", outline=""))
        self.decor.append(self.canvas.create_rectangle(m, h-16, w-m, h-12, fill="#c41e3a", outline=""))

    def open_fuel(self):
        self.launch_script("Fuel.py")

    def open_music(self):
        self.launch_script("Music.py")

    def open_weather(self):
        self.launch_script("Weather.py")

    def launch_script(self, filename):
        # Gets the folder where this Home screen file is located
        folder = os.path.dirname(os.path.abspath(__file__))
        script_path = os.path.join(folder, filename)

        if os.path.exists(script_path):
            subprocess.Popen([sys.executable, script_path])
        else:
            print(f"Could not find {filename}")

if __name__ == "__main__":
    root = tk.Tk()
    app = HomeScreen(root)
    root.mainloop()