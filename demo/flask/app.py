#!/usr/bin/env python3
# coding=utf-8

from flask import Flask, render_template, request, redirect, url_for, flash, session  
import pymysql  
  
app = Flask(__name__)  
app.secret_key = 'your_secret_key'  # 用于会话管理  
app.config['SESSION_COOKIE_NAME'] = 'session_cookie'  
  
# 数据库配置  
db_config = {  
    'host': '192.168.88.20',  
    'user': 'admin',  
    'password': 'abc123',  
    'db': 'testdb',  
    'charset': 'utf8mb4',  
    'cursorclass': pymysql.cursors.DictCursor,  
}  
  
# 连接到数据库  
connection = pymysql.connect(**db_config)  
  
@app.route('/')  
def home():  
    return render_template('home.html')  
  
# 注册接口  
@app.route('/register', methods=['GET', 'POST'])  
def register():  
    if request.method == 'POST':  
        username = request.form['username']  
        password = request.form['password']  
          
        with connection.cursor() as cursor:  
            sql = "INSERT INTO users (username, password) VALUES (%s, %s)"  
            cursor.execute(sql, (username, password))  
        connection.commit()  
        flash('注册成功！', 'success')  
        return redirect(url_for('login'))  
    return render_template('register.html')  
  
# 登录接口  
@app.route('/login', methods=['GET', 'POST'])  
def login():  
    if request.method == 'POST':  
        username = request.form['username']  
        password = request.form['password']  
          
        with connection.cursor() as cursor:  
            sql = "SELECT * FROM users WHERE username = %s"  
            cursor.execute(sql, (username,))  
            user = cursor.fetchone()  
              
            if user and user['password'] == password:  
                session['username'] = user['username']  
                flash('登录成功！', 'success')  
                return redirect(url_for('home'))  
            else:  
                flash('用户名或密码错误', 'danger')  
    return render_template('login.html')  
  
# 退出登录  
@app.route('/logout')  
def logout():  
    session.pop('username', None)  
    flash('已退出登录', 'info')  
    return redirect(url_for('home'))  
  
if __name__ == '__main__':  
    app.run(host='0.0.0.0',debug=True)
