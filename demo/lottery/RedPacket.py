#!/usr/bin/env python3
# coding=utf-8
import random

def grab_red_packet(total_amount, num_people):
    # 生成num_people-1个随机数，表示前num_people-1个人抢到的金额
    amounts = [random.uniform(0.01, total_amount) for _ in range(num_people - 1)]
    
    # 对随机数进行排序，确保金额分配合理
    amounts.sort()
    
    # 计算每个人抢到的金额
    result = []
    prev_amount = 0
    for amount in amounts:
        result.append(round(amount - prev_amount, 2))  # 保留两位小数
        prev_amount = amount
    result.append(round(total_amount - prev_amount, 2))  # 最后一个人的金额
    
    # 打乱顺序，模拟随机抢红包
    random.shuffle(result)
    
    return result

# 设置总金额和人数
total_amount = 100
num_people = 7

# 抢红包
red_packet = grab_red_packet(total_amount, num_people)

# 输出结果
for i, amount in enumerate(red_packet, 1):
    print(f"第{i}个人抢到了: {amount}元")

# 检查总金额是否为100元
print(f"总金额: {sum(red_packet)}元")
