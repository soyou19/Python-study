"""第 17 课项目 2：强口令检测。

规则来自教材 §7.18.1：长度至少 8，同时含大写字母、小写字母和数字。
"""

import re

upper_regex = re.compile(r'[A-Z]')
lower_regex = re.compile(r'[a-z]')
digit_regex = re.compile(r'\d')


def is_strong_password(password):
    if len(password) < 8:
        return False
    if not upper_regex.search(password):
        return False
    if not lower_regex.search(password):
        return False
    if not digit_regex.search(password):
        return False
    return True


for test_password in ['abcD1', 'swordfish9', 'SWORDFISH9', 'Abcdefg1']:
    print(test_password, is_strong_password(test_password))
