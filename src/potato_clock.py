"""土豆钟表 — 基于 Tkinter 的土豆造型时钟。

提供图形化的模拟时钟显示和数字时间显示，实时更新。
"""

import math
import tkinter as tk
from datetime import datetime


def compute_hand_angles(
    hour: int, minute: int, second: int
) -> tuple[float, float, float]:
    """根据给定的时分秒计算三根指针的旋转角度。

    Args:
        hour: 小时（0-23，内部自动取 12 小时制）
        minute: 分钟（0-59）
        second: 秒（0-59）

    Returns:
        (hour_angle, minute_angle, second_angle) 三元组，单位为度。
        0 度指向 12 点方向，顺时针增加。
    """
    h = hour % 12
    hour_angle = (h + minute / 60 + second / 3600) * 30
    minute_angle = (minute + second / 60) * 6
    second_angle = second * 6
    return hour_angle, minute_angle, second_angle


def format_digital_time(hour: int, minute: int, second: int) -> str:
    """将时分秒格式化为 HH:MM:SS 字符串。

    Args:
        hour: 小时（0-23）
        minute: 分钟（0-59）
        second: 秒（0-59）

    Returns:
        零填充的时间字符串，例如 "03:15:09"。
    """
    return f"{hour:02d}:{minute:02d}:{second:02d}"


class PotatoClock(tk.Tk):
    """土豆造型时钟的 Tkinter GUI。

    绘制土豆形状表盘，含模拟指针和数字时间显示。
    """

    def __init__(self) -> None:
        super().__init__()
        self.title("土豆钟表")
        self.configure(bg="#f6f1e3")
        self.resizable(False, False)

        self.canvas_size = 420
        self.canvas = tk.Canvas(
            self,
            width=self.canvas_size,
            height=self.canvas_size,
            bg="#f6f1e3",
            highlightthickness=0,
        )
        self.canvas.pack(padx=14, pady=14)

        self.digital_label = tk.Label(
            self,
            text="00:00:00",
            font=("微软雅黑", 20, "bold"),
            bg="#f6f1e3",
            fg="#3b2d20",
        )
        self.digital_label.pack(pady=(0, 12))

        self.draw_potato_body()
        self.draw_numbers()
        self.hands: dict[str, int | None] = {
            "hour": None,
            "minute": None,
            "second": None,
        }

        self.update_clock()

    def draw_potato_body(self) -> None:
        """绘制土豆主体、叶片、斑点、表盘面和中心点。"""
        pad = 20
        self.canvas.create_oval(
            pad,
            pad + 20,
            self.canvas_size - pad,
            self.canvas_size - pad - 20,
            fill="#d9b17a",
            outline="#b6854d",
            width=8,
        )
        # 叶片
        self.canvas.create_oval(
            80, 40, 180, 120, fill="#7fbf57", outline="#3f6b2e", width=4
        )
        self.canvas.create_oval(
            150, 20, 260, 110, fill="#7fbf57", outline="#3f6b2e", width=4
        )
        # 斑点
        for x, y, r in [(150, 220, 16), (240, 180, 12), (120, 280, 14), (200, 110, 10)]:
            self.canvas.create_oval(
                x - r, y - r, x + r, y + r, fill="#c69b6d", outline=""
            )
        # 表盘
        self.canvas.create_oval(
            120, 120, 300, 300, fill="#fef9e7", outline="#fff9de", width=10
        )
        self.canvas.create_oval(145, 145, 275, 275, outline="#c69b6d", width=4)
        self.canvas.create_oval(195, 195, 225, 225, fill="#8b572a", outline="#8b572a")

    def draw_numbers(self) -> None:
        """在表盘上绘制 1-12 数字标记。"""
        center = self.canvas_size / 2
        radius = 105
        font = ("微软雅黑", 14, "bold")
        for i in range(1, 13):
            angle = math.radians((i - 3) * 30)
            x = center + math.cos(angle) * radius
            y = center + math.sin(angle) * radius
            self.canvas.create_text(x, y, text=str(i), font=font, fill="#3b2d20")

    def update_clock(self) -> None:
        """刷新指针位置和数字时间显示（每 200ms 调用一次）。"""
        now = datetime.now()
        hour_angle, minute_angle, second_angle = compute_hand_angles(
            now.hour, now.minute, now.second
        )

        self.draw_hand("hour", hour_angle, length=70, width=10, color="#5b4227")
        self.draw_hand("minute", minute_angle, length=100, width=7, color="#8b572a")
        self.draw_hand("second", second_angle, length=120, width=3, color="#d25136")

        self.digital_label.config(
            text=format_digital_time(now.hour, now.minute, now.second)
        )
        self.after(200, self.update_clock)

    def draw_hand(
        self, hand_name: str, degrees: float, length: int, width: int, color: str
    ) -> None:
        """绘制单根指针，删除该指针的上一个实例。

        Args:
            hand_name: 指针键名，用于追踪实例（"hour"/"minute"/"second"）
            degrees: 旋转角度（0° = 12 点方向，顺时针）
            length: 指针长度（像素）
            width: 指针宽度（像素）
            color: 指针颜色
        """
        center = self.canvas_size / 2
        radians = math.radians(degrees - 90)
        x = center + math.cos(radians) * length
        y = center + math.sin(radians) * length

        if self.hands[hand_name] is not None:
            self.canvas.delete(self.hands[hand_name])

        self.hands[hand_name] = self.canvas.create_line(
            center, center, x, y, fill=color, width=width, capstyle=tk.ROUND
        )


if __name__ == "__main__":
    app = PotatoClock()
    app.mainloop()
