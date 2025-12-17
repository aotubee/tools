#!/usr/bin/env python3
# coding=utf-8

import requests
import json
import csv
from datetime import datetime

def fetch_and_display_stock_data_simple():
    """
    获取股票数据，在控制台显示并保存到CSV文件
    """
    try:
        # 发送请求
        url = "http://www.sanhulianghua.com:2008/v1/hsa_gupiao?token=5fad9b5d06151bf5924a470f1068049b"
        response = requests.get(url, timeout=10)
        
        # 解析JSON
        result = json.loads(response.text)
        
        # 检查状态
        if result['ret'] == 200 and result['msg'] == 'success':
            print("\n" + "=" * 60)
            print("股票代码列表".center(50))
            print("=" * 60)
            
            # 创建表格
            print(f"\n{'序号':<5} {'股票代码':<15} {'股票名称':<20}")
            print("-" * 45)
            
            stock_data = result['data']
            for index, item in enumerate(stock_data, 1):
                print(f"{index:<5} {item['code']:<15} {item['name']:<20}")
            
            print("-" * 45)
            print(f"\n总计: {len(stock_data)} 只股票")
            print(f"数据版本: {result['ver']}")
            print("=" * 60)
            
            # 保存数据到CSV文件
            save_to_csv(stock_data, result['ver'])
            
            # 返回数据供后续使用
            return stock_data
        else:
            print(f"请求失败: {result.get('msg', '未知错误')}")
            
    except requests.exceptions.Timeout:
        print("请求超时，请检查网络连接")
    except requests.exceptions.ConnectionError:
        print("网络连接错误，请检查网络设置")
    except json.JSONDecodeError:
        print("数据解析错误，API返回的数据格式不正确")
    except KeyError as e:
        print(f"数据字段缺失: {e}")
    except Exception as e:
        print(f"发生错误: {e}")
    
    return None

def save_to_csv(stock_data, version):
    """
    将股票数据保存到CSV文件
    """
    try:
        filename = "./stocks.csv"
        
        # 打开文件进行写入
        with open(filename, 'w', newline='', encoding='utf-8-sig') as csvfile:
            writer = csv.writer(csvfile)
            
            # 写入文件头信息（作为注释）
            writer.writerow(['# 股票代码列表 - 数据导出'])
            writer.writerow([f'# 数据版本: {version}'])
            writer.writerow([f'# 导出时间: {datetime.now().strftime("%Y-%m-%d %H:%M:%S")}'])
            writer.writerow([f'# 数据来源: http://www.sanhulianghua.com:2008'])
            writer.writerow([''])  # 空行分隔
            
            # 写入表头
            writer.writerow(['序号', '股票代码', '股票名称'])
            
            # 写入数据
            for index, item in enumerate(stock_data, 1):
                writer.writerow([index, item['code'], item['name']])
        
        print(f"\n✓ 数据已成功保存到: {filename}")
        print(f"  文件路径: {os.path.abspath(filename)}")
        
    except PermissionError:
        print(f"✗ 无法写入文件 {filename}，请检查文件权限或是否被其他程序占用")
    except Exception as e:
        print(f"✗ 保存文件时出错: {e}")

def display_csv_preview():
    """
    显示CSV文件内容预览
    """
    try:
        filename = "./stocks.csv"
        
        # 检查文件是否存在
        if not os.path.exists(filename):
            print(f"文件 {filename} 不存在")
            return
        
        print(f"\n📄 CSV文件内容预览 ({filename}):")
        print("-" * 40)
        
        with open(filename, 'r', encoding='utf-8-sig') as csvfile:
            lines = csvfile.readlines()
            
            # 显示前10行
            for i, line in enumerate(lines[:10]):
                # 去掉换行符并显示行号
                line_content = line.rstrip()
                if line_content.startswith('#'):
                    print(f"  {line_content}")
                elif line_content:
                    # 数据行使用不同的格式
                    print(f"  {line_content}")
            
            if len(lines) > 10:
                print(f"  ... 还有 {len(lines) - 10} 行未显示")
        
        # 显示文件大小
        file_size = os.path.getsize(filename)
        print(f"\n📊 文件信息:")
        print(f"  - 文件大小: {file_size} 字节")
        print(f"  - 行数: {len(lines)} 行")
        print(f"  - 最后修改: {datetime.fromtimestamp(os.path.getmtime(filename)).strftime('%Y-%m-%d %H:%M:%S')}")
        
    except Exception as e:
        print(f"显示文件预览时出错: {e}")

# 主程序入口
if __name__ == "__main__":
    import os
    
    print("=" * 60)
    print("股票数据获取工具".center(50))
    print("=" * 60)
    
    print("\n正在从服务器获取股票数据...")
    
    # 调用函数获取并显示数据
    stock_list = fetch_and_display_stock_data_simple()
    
    if stock_list:
        print(f"\n{'='*60}")
        print("操作完成摘要".center(50))
        print(f"{'='*60}")
        print(f"✓ 成功获取 {len(stock_list)} 条股票数据")
        print(f"✓ 数据已显示在控制台")
        print(f"✓ 数据已保存到 ./stocks.csv 文件")
        
        # 可选：显示CSV文件预览
        choice = input("\n是否查看CSV文件内容预览？(y/N): ").strip().lower()
        if choice == 'y' or choice == 'yes':
            display_csv_preview()
        
        print(f"\n{'='*60}")
        print("所有操作已完成！".center(50))
        print(f"{'='*60}")
    else:
        print(f"\n{'='*60}")
        print("操作失败".center(50))
        print(f"{'='*60}")
        print("未能获取股票数据，请检查：")
        print("1. 网络连接是否正常")
        print("2. API服务是否可用")
        print("3. 是否有文件写入权限")
