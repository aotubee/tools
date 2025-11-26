#!/usr/bin/env python3
# coding=utf-8

import tkinter as tk
import random
import math


# 创建主窗口
root = tk.Tk()
root.title("抽奖转盘")
root.geometry("400x400")

# 创建一个画布用于绘制转盘
canvas = tk.Canvas(root, width=300, height=300)
canvas.pack(pady=20)

# 奖品列表
prizes = ["一等奖", "二等奖", "三等奖", "谢谢参与", "幸运奖"]

# 绘制转盘
angle = 0
for prize in prizes:
    arc = canvas.create_arc(50, 50, 250, 250, start=angle, extent=72, fill=random.choice(['red', 'green', 'blue', 'yellow', 'purple']))
    canvas.create_text(150, 150, text=prize, angle=angle + 36)
    angle += 72

# 抽奖函数
def spin():
    rotations = random.randint(3, 8)
    total_angle = rotations * 360 + random.randint(0, 360)
    canvas.after(10, lambda: animate_spin(total_angle))


# 动画旋转函数
def animate_spin(angle):
    canvas.delete("all")
    current_angle = 0
    for prize in prizes:
        arc = canvas.create_arc(50, 50, 250, 250, start=current_angle, extent=72, fill=random.choice(['red', 'green', 'blue', 'yellow', 'purple']))
        canvas.create_text(150, 150, text=prize, angle=current_angle + 36)
        current_angle += 72

    canvas.rotate(150, 150, angle)
    if angle > 0:
        canvas.after(10, lambda: animate_spin(angle - 10))
    else:
        index = random.randint(0, len(prizes) - 1)
        result_label.config(text=f"恭喜你获得: {prizes[index]}")


# 抽奖按钮
spin_button = tk.Button(root, text="开始抽奖", command=spin)
spin_button.pack()

# 显示结果的标签
result_label = tk.Label(root, text="")
result_label.pack(pady=20)

root.mainloop()
