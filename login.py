#!/usr/bin/env python3
# coding=utf-8

import pymysql  
  
# 连接数据库
connection = pymysql.connect(host='192.168.88.20',
                             user='root',
                             password='Abcd@1234',
                             database='testdb',
                             charset='utf8mb4',
                             cursorclass=pymysql.cursors.DictCursor)
 
try:
    with connection.cursor() as cursor:
        # 创建表
        # cursor.execute("CREATE TABLE users (id INT AUTO_INCREMENT PRIMARY KEY, username VARCHAR(255), password VARCHAR(255))")
 
        # 用户输入的凭据
        username = input("Enter username: ")
        password = input("Enter password: ")
 
        # SQL查询
        sql = "SELECT * FROM user WHERE username=%s AND password=%s"
        cursor.execute(sql, (username, password))
 
        # 检查是否存在用户
        user = cursor.fetchone()
        if user:
            print("登录成功！")
        else:
            print("用户名或密码错误。")
 
finally:
    connection.close()
