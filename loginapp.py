#!/usr/bin/env python3
# coding=utf-8

import pymysql  
from pymysql import MySQLError  
  
# 数据库连接配置  
DB_CONFIG = {  
    'host': '192.168.88.20',  
    'user': 'root', 
    'password': 'Abcd@1234', 
    'database': 'testdb', 
    'charset': 'utf8mb4',  
    'cursorclass': pymysql.cursors.DictCursor  
}  
  
def create_connection():  
    """创建数据库连接"""  
    connection = None  
    try:  
        connection = pymysql.connect(**DB_CONFIG)  
        print("MySQL Database connection successful")  
    except MySQLError as e:  
        print(f"The error '{e}' occurred")  
    return connection  
  
def create_user(connection, username, password):  
    """创建新用户"""  
    try:  
        with connection.cursor() as cursor:  
            # SQL 插入语句  
            sql = "INSERT INTO user (username, password) VALUES (%s, %s)"  
            cursor.execute(sql, (username, password))  
          
        # 提交到数据库执行  
        connection.commit()  
        return True  
    except MySQLError as e:  
        print(f"Error: {e}")  
        return False  
  
def user_login(connection, username, password):  
    """用户登录"""  
    try:  
        with connection.cursor() as cursor:  
            # SQL 查询语句  
            sql = "SELECT * FROM user WHERE username = %s AND password = %s"  
            cursor.execute(sql, (username, password))  
            result = cursor.fetchone()  
            return result is not None  
    except MySQLError as e:  
        print(f"Error: {e}")  
        return False  
  
def main():  
    connection = create_connection()  
  
    if connection:  
        while True:  
            print("\n1. Register")  
            print("2. Login")  
            print("3. Exit")  
  
            choice = input("Enter choice: ")  
  
            if choice == '1':  
                username = input("Enter username: ")  
                password = input("Enter password: ")  
                if create_user(connection, username, password):  
                    print("User created successfully")  
                else:  
                    print("Failed to create user")  
  
            elif choice == '2':  
                username = input("Enter username: ")  
                password = input("Enter password: ")  
                if user_login(connection, username, password):  
                    print("Login successful")  
                else:  
                    print("Login failed")  
  
            elif choice == '3':  
                break  
  
            else:  
                print("Invalid choice, please try again.")  
  
        connection.close()  
        print("MySQL connection is closed")  
  
if __name__ == "__main__":  
    main()
