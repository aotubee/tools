#!/usr/bin/env python3
# coding=utf-8

import baostock as bs
import pandas as pd
    
# 登陆系统
lg = bs.login()

#### 获取沪深A股估值指标(日频)数据 ####
# peTTM    滚动市盈率
# psTTM    滚动市销率
# pcfNcfTTM    滚动市现率
# pbMRQ    市净率
rs = bs.query_history_k_data_plus("sz.002782",
	"date,code,close,peTTM,pbMRQ,psTTM,pcfNcfTTM",
	start_date='2025-12-01', end_date='2025-12-09', 
	frequency="d", adjustflag="3")

#### 打印结果集 ####
result_list = []
while (rs.error_code == '0') & rs.next():
	# 获取一条记录，将记录合并在一起
	result_list.append(rs.get_row_data())
result = pd.DataFrame(result_list, columns=rs.fields)

print(result)
    
# 登出系统
bs.logout()
