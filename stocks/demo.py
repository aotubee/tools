#!/usr/bin/env python3
# coding=utf-8

import requests
from datetime import datetime


def get_stock_price_by_slh(stock_code, token):
    """
    使用散户量化API获取股票实时价格
    :param stock_code: 6位股票代码，例如 '000568'
    :param token: 从官网获取的账户令牌
    :return: 最新价格（元）或错误信息
    """
    url = "http://www.sanhulianghua.com:2008/v1/hsa_fenshi"
    params = {
        'token': token,    # 你的token
        'code': stock_code,
        'all': '0',       # 0:只获取最新数据；1:获取全日数据
        'simple': '1'    # 1:精简数据，速度更快
    }

    try:
        response = requests.get(url, params=params, timeout=5)
        data = response.json()
        
        # 检查返回状态
        if data.get('ret') == 200:
            # 获取参数
            JiaGe = data['data'][0]['JiaGe'] / 1000.0
            JunJia = data['data'][0]['JunJia'] / 1000.0
            ZongLiang = data['data'][0]['ZongLiang']
            JinE = data['data'][0]['JinE']  / 100000000
            stock_time = data['data'][0]['ShiJian']
            stock_code = data.get('stock_code') # 股票代码
            stock_name = data.get('stock_name') #股票名称
            stock_date = data.get('stock_date') # 行情日期

            # 返回所需要的参数 
            return f"{stock_name}({stock_code})\n 日期：{stock_date}\n 时间：{stock_time} \n 成交金额(亿)：{JinE}\n 总量：{ZongLiang}\n 最新价格: {JiaGe:.2f} 元\n 均价: {JunJia:.2f} 元"
        else:
            return f"请求失败: {data.get('msg', '未知错误')}"
            
    except Exception as e:
        return f"接口调用异常: {e}"

if __name__ == "__main__":
    your_token = "5fad9b5d06151bf5924a470f1068049b"  # 请在此处替换你的真实token
    result = get_stock_price_by_slh("000568", your_token)
    print(result)
