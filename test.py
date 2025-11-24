# 原代码（CodeRabbit标注红色警告）
user_input = input("请输入用户名：")
sql = f"SELECT * FROM users WHERE name = '{user_input}'"  # 风险：SQL注入

# CodeRabbit的修复建议（可直接复制替换）
import sqlite3
user_input = input("请输入用户名：")
sql = "SELECT * FROM users WHERE name = ?"
cursor.execute(sql, (user_input,))  # 安全：参数化查询