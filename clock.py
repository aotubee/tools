#!/usr/bin/env python3
# coding=utf-8

# coding=utf-8
import time
from datetime import datetime

while True:
    # 获取实时时间并格式化
    now_time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    # 关键：\r 光标回到行首，实现覆盖刷新，不刷屏
    print(f"当前时间：{now_time}", end="\r")

    # 每秒刷新一次
    time.sleep(1)
