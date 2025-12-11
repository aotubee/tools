#!/usr/bin/env python3
# coding=utf-8

import baostock as bs
import pandas as pd
    
# 登陆系统
lg = bs.login()

# 获取证券基本资料
rs = bs.query_stock_basic(code="sz.002821")
  
# 打印结果集
data_list = []
while (rs.error_code == '0') & rs.next():
    # 获取一条记录，将记录合并在一起
    data_list.append(rs.get_row_data())
    result = pd.DataFrame(data_list, columns=rs.fields)

print(result)
    
# 登出系统
bs.logout()
