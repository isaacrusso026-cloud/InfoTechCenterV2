import tkinter as tk
import winsound
import threading

class MusicScreen:
    def __init__(self, root):
        self.root = root
        self.root.title("Galactic Defense Interface - Music")
        self.root.geometry("1300x820")
        self.root.configure(bg="#07070c")

        self.canvas = tk.Canvas(root, bg="#07070c", highlightthickness=0)
        self.canvas.pack(fill="both", expand=True)
        self.decor = []

        # Header
        tk.Label(root, text="GALACTIC DEFENSE FORCE", font=("Times New Roman", 13, "bold"),
                 fg="#c9a84c", bg="#07070c").place(relx=0.5, rely=0.035, anchor="center")

        tk.Label(root, text="AUDIO SYSTEMS", font=("Times New Roman", 28, "bold"),
                 fg="#e8e6e3", bg="#07070c").place(relx=0.5, rely=0.09, anchor="center")

        # ========== CURRENTLY PLAYING ==========
        now_frame = tk.Frame(root, bg="#0f0f16", padx=25, pady=12)
        now_frame.place(relx=0.5, rely=0.185, anchor="center")

        tk.Label(now_frame, text="CURRENTLY PLAYING", font=("Times New Roman", 10, "bold"),
                 fg="#c9a84c", bg="#0f0f16").pack()

        self.song_label = tk.Label(now_frame, text="Gregorian Frequency — Chant of the Void",
                                   font=("Times New Roman", 15, "bold"),
                                   fg="#e8e6e3", bg="#0f0f16")
        self.song_label.pack(pady=(5, 2))

        self.artist_label = tk.Label(now_frame, text="Station: Imperial Classical",
                                     font=("Times New Roman", 11),
                                     fg="#8a9bb0", bg="#0f0f16")
        self.artist_label.pack()

        # ========== OTHER SONGS YOU MIGHT LIKE ==========
        tk.Label(root, text="OTHER SONGS YOU MIGHT LIKE", font=("Times New Roman", 11, "bold"),
                 fg="#c9a84c", bg="#07070c").place(relx=0.5, rely=0.275, anchor="center")

        # Use a wider frame and proper spacing
        recommend_frame = tk.Frame(root, bg="#07070c")
        recommend_frame.place(relx=0.5, rely=0.33, anchor="center")

        recommendations = [
            "Red Dust Road",
            "Halo of Steel",
            "Venetian Night",
            "March of Ash",
            "Starlight Psalm"
        ]

        for song in recommendations:
            btn = tk.Button(
                recommend_frame,
                text=song,
                font=("Times New Roman", 10),
                bg="#1a1a24",
                fg="#8a9bb0",
                relief="flat",
                padx=12,
                pady=5,
                command=lambda s=song: self.play_song(s)
            )
            btn.pack(side="left", padx=8)   # more horizontal space between buttons

        # ========== PLAYLISTS + STATIONS ==========
        content = tk.Frame(root, bg="#07070c")
        content.place(relx=0.5, rely=0.60, anchor="center")

        # Playlists
        playlist_frame = tk.Frame(content, bg="#0f0f16", padx=14, pady=10)
        playlist_frame.grid(row=0, column=0, padx=20, sticky="n")

        tk.Label(playlist_frame, text="PLAYLISTS", font=("Times New Roman", 12, "bold"),
                 fg="#c9a84c", bg="#0f0f16").pack(pady=(0, 8))

        playlists = ["Duty Playlist", "Night Drive", "Combat Focus", "Sacred Hymns", "Long Haul", "Quiet Hours"]
        for pl in playlists:
            tk.Button(playlist_frame, text=pl, font=("Times New Roman", 11),
                      bg="#1a1a24", fg="#e8e6e3", relief="flat", anchor="w",
                      width=14, padx=10, pady=4,
                      command=lambda p=pl: self.select_playlist(p)).pack(pady=2)

        # Stations
        station_frame = tk.Frame(content, bg="#0f0f16", padx=14, pady=10)
        station_frame.grid(row=0, column=1, padx=20, sticky="n")

        tk.Label(station_frame, text="MUSIC STATIONS", font=("Times New Roman", 12, "bold"),
                 fg="#c9a84c", bg="#0f0f16").pack(pady=(0, 7))

        music_stations = ["Imperial Classical", "Red Sector Radio", "Voidwave FM", "Sanctum Beats", "Frontier Sound"]
        for st in music_stations:
            tk.Button(station_frame, text=st, font=("Times New Roman", 11),
                      bg="#1a1a24", fg="#e8e6e3", relief="flat", anchor="w",
                      width=16, padx=10, pady=3,
                      command=lambda s=st: self.select_station(s, "music")).pack(pady=2)

        tk.Label(station_frame, text="TALK RADIO", font=("Times New Roman", 12, "bold"),
                 fg="#c9a84c", bg="#0f0f16").pack(pady=(12, 7))

        talk_stations = ["Command Frequency", "Pilgrim's Channel", "War Report Live", "The Long Sermon"]
        for st in talk_stations:
            tk.Button(station_frame, text=st, font=("Times New Roman", 11),
                      bg="#1a1a24", fg="#e8e6e3", relief="flat", anchor="w",
                      width=16, padx=10, pady=3,
                      command=lambda s=st: self.select_station(s, "talk")).pack(pady=2)

        # Return
        tk.Button(root, text="  RETURN  ", font=("Times New Roman", 12, "bold"),
                  bg="#1a120a", fg="#c9a84c", relief="flat", padx=18, pady=7,
                  command=self.root.destroy).place(relx=0.5, rely=0.88, anchor="center")

        # Footer
        tk.Label(root, text="AUTHORIZED PERSONNEL ONLY   •   DUTY ETERNAL   •   SYSTEMS NOMINAL",
                 font=("Times New Roman", 10), fg="#4a4535", bg="#07070c").place(relx=0.5, rely=0.94, anchor="center")

        self.canvas.bind("<Configure>", self.draw_lines)

    def draw_lines(self, event=None):
        for item in self.decor:
            self.canvas.delete(item)
        self.decor.clear()
        w = self.canvas.winfo_width()
        h = self.canvas.winfo_height()
        m = 16
        self.decor.append(self.canvas.create_rectangle(m, 9, w-m, 13, fill="#c41e3a", outline=""))
        self.decor.append(self.canvas.create_rectangle(m+38, 19, w-m-38, 23, fill="#c9a84c", outline=""))
        self.decor.append(self.canvas.create_rectangle(m+76, 29, w-m-76, 33, fill="#00bfff", outline=""))
        self.decor.append(self.canvas.create_rectangle(m+76, h-33, w-m-76, h-29, fill="#00bfff", outline=""))
        self.decor.append(self.canvas.create_rectangle(m+38, h-23, w-m-38, h-19, fill="#c9a84c", outline=""))
        self.decor.append(self.canvas.create_rectangle(m, h-13, w-m, h-9, fill="#c41e3a", outline=""))

    def play_beep(self, freq=600, duration=120):
        def _beep():
            try:
                winsound.Beep(freq, duration)
            except:
                pass
        threading.Thread(target=_beep, daemon=True).start()

    def play_song(self, song):
        self.song_label.config(text=song)
        self.artist_label.config(text="Selected from recommendations")
        self.play_beep(700, 150)

    def select_playlist(self, playlist):
        self.song_label.config(text=f"Now playing from: {playlist}")
        self.artist_label.config(text="Playlist")
        self.play_beep(550, 130)

    def select_station(self, station, kind):
        self.song_label.config(text=f"Tuned to: {station}")
        self.artist_label.config(text="Music Station" if kind == "music" else "Talk Radio")
        self.play_beep(650 if kind == "music" else 450, 140)

if __name__ == "__main__":
    root = tk.Tk()
    app = MusicScreen(root)
    root.mainloop()