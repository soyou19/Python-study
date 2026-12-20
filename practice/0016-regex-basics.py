"""第 16 课示例：正则表达式入门小工具。

运行：python 0016-regex-basics.py
只用标准库 re，不需要安装任何第三方包。
"""

import re

text = """您好，请拨打 415-555-4242 或 212-555-0000。
订单 A-12 已经发出，订单 B-345 还在路上。
客服邮箱：Help@Example.COM，备用邮箱：ops@example.com。"""

# 1) findall：模式里没有分组 → 得到字符串列表
phone_regex = re.compile(r'\d{3}-\d{3}-\d{4}')
print('全部电话：', phone_regex.findall(text))

# 2) 有分组：每个匹配变成元组，可以拆开看
phone_regex = re.compile(r'(\d{3})-(\d{3}-\d{4})')
for area, number in phone_regex.findall(text):
    print('区号', area, '→', number)

# 3) sub 加反向引用：只保留前三位，后七位打码
print(phone_regex.sub(r'\1-***-****', text))

# 4) VERBOSE：把订单号模式拆成带注释的多行
order_regex = re.compile(r'''
    ([A-Z])     # 订单前缀：一个大写字母
    -           # 短横
    (\d+)       # 一串数字
''', re.VERBOSE)
for prefix, number in order_regex.findall(text):
    print('订单', prefix, '编号', number)

# 5) IGNORECASE：大小写都算邮箱
email_regex = re.compile(r'[a-z0-9._%+-]+@[a-z0-9.-]+\.[a-z]{2,4}', re.IGNORECASE)
print('全部邮箱：', email_regex.findall(text))
