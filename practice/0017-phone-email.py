"""第 17 课项目 1：从文本里提取电话号码和邮箱地址。

运行：python 0017-phone-email.py
不用剪贴板，示例文本直接写在变量 text 里，只依赖标准库 re。
"""

import re

phone_regex = re.compile(r'''(
    (\d{3}|\(\d{3}\))?                # 区号：415 或 (415)
    (\s|-|\.)?                        # 可选分隔符
    (\d{3})                           # 前三位
    (\s|-|\.)                         # 分隔符
    (\d{4})                           # 后四位
    (\s*(ext|x|ext.)\s*(\d{2,5}))?    # 可选分机号
    )''', re.VERBOSE)

email_regex = re.compile(r'''(
    [a-zA-Z0-9._%+-]+      # 用户名
    @                      # @ 符号
    [a-zA-Z0-9.-]+         # 域名
    (\.[a-zA-Z]{2,4})      # 后缀，例如 .com
    )''', re.VERBOSE)

text = """请拨打 415-555-4242 或 (212) 555-0000 联系前台，
也可以打 555-1234 留言。紧急情况请拨 800.420.7240 x99。
邮箱：help@example.com 或 media@example.org。"""

matches = []
for groups in phone_regex.findall(text):
    area = groups[1].strip('()')          # (212) → 212；没有区号时是空串
    phone_num = groups[3] + '-' + groups[5]
    if area:
        phone_num = area + '-' + phone_num
    if groups[8] != '':                   # 有分机号就接在后面
        phone_num += ' x' + groups[8]
    matches.append(phone_num)

for groups in email_regex.findall(text):
    matches.append(groups[0])             # 第一个括号组就是整段邮箱

if matches:
    print('\n'.join(matches))
else:
    print('没有找到电话号码或邮箱地址。')
