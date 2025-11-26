#!/usr/bin/env python3
# coding=utf-8
import random

def grab_red_packet(total_amount, num_people):
    """
    模拟抢红包功能
    :param total_amount: 红包总金额（单位：分，避免浮点数运算误差）
    :param num_people: 抢红包的人数
    :return: 返回每个人抢到的金额列表
    """
    total_amount = total_amount * 100  # 转换为分
    amounts = []
    for i in range(num_people - 1):
        # 随机分配金额，确保至少1分，且剩余金额足够分配
        max_amount = total_amount - (num_people - i - 1)
        amount = random.randint(1, max_amount)
        amounts.append(amount)
        total_amount -= amount
    amounts.append(total_amount)  # 最后一个人拿剩余金额
    amounts = [round(amount / 100, 2) for amount in amounts]  # 转换回元
    return amounts

# 参数设置
total_money = 100  # 总金额100元
num_people = 7  # 7个人

# 抢红包
result = grab_red_packet(total_money, num_people)

# 输出结果
print("每个人抢到的金额：")
for i, amount in enumerate(result):
    print(f"{i + 1}号: {amount}元")
