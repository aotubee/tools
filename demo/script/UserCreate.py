#!/usr/bin/env python3
# coding=utf-8

#!/usr/bin/env python3
# coding=utf-8

import pymysql
 
# 打开数据库
db = pymysql.connect(host='192.168.88.20',
                     user='root',
                     password='Abcd@1234',
                     database='testdb')
 
try:
    # 使用 cursor() 方法创建一个游标对象 cursor
    with db.cursor() as cursor:
        # 使用 execute() 方法执行 SQL，如果表存在则删除
        sql = """CREATE TABLE users (
            ID INT AUTO_INCREMENT PRIMARY KEY,
            username VARCHAR(255) NOT NULL UNIQUE,
            password VARCHAR(255) NOT NULL,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,  
            updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP 
         )"""
        cursor.execute(sql)
except pymysql.MySQLError as e:
    print(f"Error: {e}")
finally:
    # 关闭数据库连接
    db.close()
