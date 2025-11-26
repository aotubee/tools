#!/usr/bin/env python3
# coding=utf-8

import random

def qhb(qian, suoyouren):
    qian = qian * 100
    shuliang = []
    for i in range(suoyouren -1):
        max_amount = qian - (suoyouren - i - 1)
