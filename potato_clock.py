import tkinter as tk
import math
from datetime import datetime

class PotatoClock(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("土豆钟表")
        self.configure(bg="#f6f1e3")
        self.resizable(False, False)

        self.canvas_size = 420
        self.canvas = tk.Canvas(self, width=self.canvas_size, height=self.canvas_size, bg="#f6f1e3", highlightthickness=0)
        self.canvas.pack(padx=14, pady=14)

        self.digital_label = tk.Label(self, text="00:00:00", font=("微软雅黑", 20, "bold"), bg="#f6f1e3", fg="#3b2d20")
        self.digital_label.pack(pady=(0, 12))

        self.draw_potato_body()
        self.draw_numbers()
        self.hands = {
            'hour': None,
            'minute': None,
            'second': None,
        }

        self.update_clock()

    def draw_potato_body(self):
        pad = 20
        self.canvas.create_oval(pad, pad + 20, self.canvas_size - pad, self.canvas_size - pad - 20, fill="#d9b17a", outline="#b6854d", width=8)
        self.canvas.create_oval(80, 40, 180, 120, fill="#7fbf57", outline="#3f6b2e", width=4)
        self.canvas.create_oval(150, 20, 260, 110, fill="#7fbf57", outline="#3f6b2e", width=4)

        for x, y, r in [(150, 220, 16), (240, 180, 12), (120, 280, 14), (200, 110, 10)]:
            self.canvas.create_oval(x - r, y - r, x + r, y + r, fill="#c69b6d", outline="")

        self.canvas.create_oval(120, 120, 300, 300, fill="#fef9e7", outline="#fff9de", width=10)
        self.canvas.create_oval(145, 145, 275, 275, outline="#c69b6d", width=4)
        self.canvas.create_oval(195, 195, 225, 225, fill="#8b572a", outline="#8b572a")

    def draw_numbers(self):
        center = self.canvas_size / 2
        radius = 105
        font = ("微软雅黑", 14, "bold")
        for i in range(1, 13):
            angle = math.radians((i - 3) * 30)
            x = center + math.cos(angle) * radius
            y = center + math.sin(angle) * radius
            self.canvas.create_text(x, y, text=str(i), font=font, fill="#3b2d20")

    def update_clock(self):
        now = datetime.now()
        hours = now.hour % 12
        minutes = now.minute
        seconds = now.second

        hour_deg = (hours + minutes / 60 + seconds / 3600) * 30
        minute_deg = (minutes + seconds / 60) * 6
        second_deg = seconds * 6

        self.draw_hand('hour', hour_deg, length=70, width=10, color="#5b4227")
        self.draw_hand('minute', minute_deg, length=100, width=7, color="#8b572a")
        self.draw_hand('second', second_deg, length=120, width=3, color="#d25136")

        self.digital_label.config(text=now.strftime('%H:%M:%S'))
        self.after(200, self.update_clock)

    def draw_hand(self, hand_name, degrees, length, width, color):
        center = self.canvas_size / 2
        radians = math.radians(degrees - 90)
        x = center + math.cos(radians) * length
        y = center + math.sin(radians) * length

        if self.hands[hand_name] is not None:
            self.canvas.delete(self.hands[hand_name])

        self.hands[hand_name] = self.canvas.create_line(center, center, x, y, fill=color, width=width, capstyle=tk.ROUND)

if __name__ == '__main__':
    app = PotatoClock()
    app.mainloop()
