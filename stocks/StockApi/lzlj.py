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
        'code': stock_code,
        'all': '1',       # 0:只获取最新数据；1:获取全日数据
        'simple': '1',    # 1:精简数据，速度更快
        'token': token    # 你的token
    }

    try:
        response = requests.get(url, params=params, timeout=5)
        data = response.json()
        
        # 检查返回状态
        if data.get('ret') == 200:
            # 价格单位是“0.1分”，所以需要除以1000得到“元”
            latest_price = data['data'][0]['JiaGe'] / 1000.0
            stock_name = data.get('stock_name', '未知')
            return f"股票 {stock_name}({stock_code}) 最新价格: {latest_price:.2f} 元"
        else:
            return f"请求失败: {data.get('msg', '未知错误')}"
            
    except Exception as e:
        return f"接口调用异常: {e}"

# 使用示例 - 请将 'your_token_here' 替换为你自己的token
if __name__ == "__main__":
    your_token = "5fad9b5d06151bf5924a470f1068049b"  # 请在此处替换你的真实token
    result = get_stock_price_by_slh("000568", your_token)
    print(result)
