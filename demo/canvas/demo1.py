#!/usr/bin/env python3
# coding=utf-8

import tkinter as tk
import math
import random

class LotteryWheel:
    def __init__(self, root, prizes):
        self.root = root
        self.root.title("抽奖转盘")
        self.canvas = tk.Canvas(root, width=400, height=400, bg='white')
        self.canvas.pack()

        self.center_x, self.center_y = 200, 200
        self.radius = 150
        self.num_segments = len(prizes)
        self.angle_per_segment = 360 / self.num_segments
        self.prizes = prizes

        self.draw_wheel()
        self.spin_button = tk.Button(root, text="抽奖", command=self.spin)
        self.spin_button.pack(pady=20)

        self.pointer_x, self.pointer_y = self.center_x, self.center_y - 50
        self.draw_pointer()

    def draw_wheel(self):
        for i, prize in enumerate(self.prizes):
            angle = math.radians(self.angle_per_segment * i - 90)
            x = self.center_x + self.radius * math.cos(angle) - 20
            y = self.center_y - self.radius * math.sin(angle) - 20
            self.canvas.create_text(x, y, text=prize, fill='black', font=('Helvetica', 12))

    def draw_pointer(self):
        self.pointer = self.canvas.create_line(self.center_x, self.center_y, self.pointer_x, self.pointer_y, width=2, fill='red')

    def spin(self):
        total_degrees = random.randint(1, 360 * 5)  # Spin for a random number of degrees between 1 and 1800
        degrees_per_frame = 10  # Degrees to rotate per frame
        frames = total_degrees // degrees_per_frame

        def rotate_wheel(frame):
            if frame <= frames:
                angle = math.radians(frame * degrees_per_frame)
                new_pointer_x = self.center_x + 10 * math.cos(angle)
                new_pointer_y = self.center_y - 10 * math.sin(angle) - 50
                self.canvas.coords(self.pointer, self.center_x, self.center_y, new_pointer_x, new_pointer_y)
                self.root.after(50, rotate_wheel, frame + 1)
            else:
                final_angle = math.radians(total_degrees)
                segment_index = int((math.degrees(final_angle) + 90) % 360 / self.angle_per_segment)
                print(f"恭喜你，你抽中了：{self.prizes[segment_index]}")
                self.reset_pointer()

        rotate_wheel(0)

    def reset_pointer(self):
        self.canvas.coords(self.pointer, self.center_x, self.center_y, self.pointer_x, self.pointer_y)

if __name__ == "__main__":
    root = tk.Tk()
    prizes = ["奖品1", "奖品2", "奖品3", "奖品4", "奖品5", "奖品6"]
    app = LotteryWheel(root, prizes)
    root.mainloop()
