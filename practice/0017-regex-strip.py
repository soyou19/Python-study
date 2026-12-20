"""第 17 课项目 3：strip() 的正则表达式版本。

regex_strip(text)       去掉两端的空白字符
regex_strip(text, chars) 去掉两端属于 chars 的字符
"""

import re


def regex_strip(text, chars=None):
    if chars == '':
        return text
    if chars is None:
        edge = r'\s'
    else:
        edge = '[' + re.escape(chars) + ']'
    pattern = '^' + edge + '+|' + edge + '+$'
    return re.sub(pattern, '', text)


print(repr(regex_strip('  hello world  ')))
print(repr(regex_strip('xxhelloxx', 'x')))
print(repr(regex_strip('--hi--', '-')))
print(repr(regex_strip('aabcaa', 'ab')))
print(regex_strip('  hello  ') == '  hello  '.strip())
