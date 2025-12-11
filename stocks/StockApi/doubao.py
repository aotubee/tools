#!/usr/bin/env python3
# coding=utf-8

import requests

def get_stock_price_by_slh(stock_code: str, token: str) -> str:
    """ 散户量化API获取股票实时数据 """
    url = "http://www.sanhulianghua.com:2008/v1/hsa_fenshi"
    params = {
        'token': token,
        'code': stock_code,
        'all': '0',    # 0=仅最新数据 | 1=全日数据
        'simple': '1'  # 1=精简数据，提升速度
    }

    try:
        # 接口请求与数据解析
        resp = requests.get(url, params=params, timeout=5)
        data = resp.json()

        if data.get('ret') == 200:
            # 提取核心数据并单位转换
            stock_data = data['data'][0]
            return (
                f"{data.get('stock_name')}({data.get('stock_code')})\n"
                f"  日期：{data.get('stock_date')}\n"
                f"  时间：{stock_data['ShiJian']}\n"
                f"  成交金额(亿)：{stock_data['JinE']/100000000:.2f}\n"
                f"  总量：{stock_data['ZongLiang']}\n"
                f"  最新价格：{stock_data['JiaGe']/1000:.2f} 元\n"
                f"  均价：{stock_data['JunJia']/1000:.2f} 元"
            )
        return f"请求失败：{data.get('msg', '未知错误')}"

    except Exception as e:
        return f"接口调用异常：{str(e)}"

if __name__ == "__main__":
    TOKEN = "5fad9b5d06151bf5924a470f1068049b"
    print(get_stock_price_by_slh("000568", TOKEN))
