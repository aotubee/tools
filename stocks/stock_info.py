#!/usr/bin/env python3
# coding=utf-8

import requests

def get_stock_info(code, token):
    """使用散户量化API查询股票信息"""
    url = "http://www.sanhulianghua.com:2008/v1/hsa_fenshi"
    params = {'token': token, 'code': code, 'all': '0', 'simple': '1'}

    try:
        data = requests.get(url, params=params, timeout=5).json()
        if data.get('ret') != 200:
            return f"请求失败: {data.get('msg', '未知错误')}"

        # 解析核心数据
        latest = data['data'][0]
        info = {
            '名称': data.get('stock_name'),
            '代码': data.get('stock_code'),
            '日期': data.get('stock_date'),
            '时间': latest['ShiJian'],
            '最新价': f"{latest['JiaGe'] / 1000:.2f}",
            '成交额': f"{latest['JinE'] / 1e8:.2f}亿",
            '成交量': f"{latest['ZongLiang']:,}手"
        }
        
        # 格式化输出
        return "\n".join([f"{k}: {v}" for k, v in info.items()])
        
    except Exception as e:
        return f"接口异常: {e}"

if __name__ == "__main__":
    token = "5fad9b5d06151bf5924a470f1068049b"
    code = input("输入股票代码: ").strip()
    print(f"\n查询结果:\n{'-'*20}\n{get_stock_info(code, token)}")
