#!/usr/bin/env python3
# coding=utf-8

#!/usr/bin/env python3
# coding=utf-8

import pymysql
 
# 打开数据库
mydb = pymysql.connect(
    host='192.168.101.155',
    user='root',
    password='Abcd@1234',
)
 
# 使用 cursor() 方法创建一个游标对象 cursor
# mycursor = mydb.cursor()
 
try:
    # 创建游标对象
    with mydb.cursor() as mycursor:
        # 使用 execute() 方法执行 SQL，如果表存在则删除
        mycursor.execute("CREATE DATABASE testdb")
except pymysql.MySQLError as e:
    print(f"Error: {e}")
finally:
    # 关闭数据库连接
    mydb.close()
