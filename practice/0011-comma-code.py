# 第 11 课 · 项目：逗号代码
# 运行：python 0011-comma-code.py
def comma_code(items):
    if len(items) == 0:
        return ''
    if len(items) == 1:
        return items[0]
    if len(items) == 2:
        return items[0] + ' and ' + items[1]

    result = ''
    for i in range(len(items) - 1):
        result += items[i] + ', '
    return result + 'and ' + items[-1]

spam = ['apples', 'bananas', 'tofu', 'cats']
print(comma_code(spam))
print(comma_code(['apples', 'bananas']))
print(comma_code(['tofu']))
print('空列表返回：[' + comma_code([]) + ']')
