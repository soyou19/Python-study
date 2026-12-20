"""第 17 课项目 1 的剪贴板版（教材原版入口）。

运行前需要先安装：
    pip install pyperclip

用法：复制一段含电话或邮箱的文字，再运行本文件。
注意：当前教学环境没有安装 pyperclip，这个文件只通过了语法检查，
没有在课堂上实际运行；可运行版见 0017-phone-email.py。
"""

import re
import pyperclip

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

text = str(pyperclip.paste())

matches = []
for groups in phone_regex.findall(text):
    area = groups[1].strip('()')
    phone_num = groups[3] + '-' + groups[5]
    if area:
        phone_num = area + '-' + phone_num
    if groups[8] != '':
        phone_num += ' x' + groups[8]
    matches.append(phone_num)

for groups in email_regex.findall(text):
    matches.append(groups[0])

if matches:
    pyperclip.copy('\n'.join(matches))
    print('已复制到剪贴板：')
    print('\n'.join(matches))
else:
    print('没有找到电话号码或邮箱地址。')
