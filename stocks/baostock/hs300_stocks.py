#!/usr/bin/env python3
# coding=utf-8

import baostock as bs
import pandas as pd

# 登陆系统
bs.login()

# 获取上证50成分股
rs = bs.query_sz50_stocks()

# 打印结果集
sz50_stocks = []
while (rs.error_code == '0') & rs.next():
    # 获取一条记录，将记录合并在一起
    sz50_stocks.append(rs.get_row_data())
result = pd.DataFrame(sz50_stocks, columns=rs.fields)


# 获取沪深300成分股
hs = bs.query_hs300_stocks()

# 打印结果集
hs300_stocks = []
while (hs.error_code == '0') & hs.next():
    # 获取一条记录，将记录合并在一起
    hs300_stocks.append(hs.get_row_data())
hs.result = pd.DataFrame(hs300_stocks, columns=hs.fields)

# 输出结果
#print(sz.result)
print(hs.result)

# 登出系统
bs.logout()
