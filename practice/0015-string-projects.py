# 第 15 课可运行示例：三个字符串项目（不依赖第三方模块）
# 下列口令只是教学用假数据，不要放入真实口令。
PASSWORDS = {
    'email': 'demo-email-code',
    'blog': 'demo-blog-code',
    'luggage': '12345',
}


def find_password(account):
    """按账号名查找演示口令；找不到时返回 None。"""
    if account in PASSWORDS:
        return PASSWORDS[account]
    return None


def add_bullets(text):
    """在每一行前面加上一个星号和一个空格。"""
    lines = text.split('\n')
    for i in range(len(lines)):
        lines[i] = '* ' + lines[i]
    return '\n'.join(lines)


def print_table(table_data):
    """每一列都按该列最长的字符串宽度右对齐。"""
    col_widths = [0] * len(table_data)
    for col in range(len(table_data)):
        for item in table_data[col]:
            col_widths[col] = max(col_widths[col], len(item))

    for row in range(len(table_data[0])):
        row_text = []
        for col in range(len(table_data)):
            row_text.append(table_data[col][row].rjust(col_widths[col]))
        print(' '.join(row_text))


for account in ['email', 'library']:
    password = find_password(account)
    if password is None:
        print('没有名为 ' + account + ' 的账号')
    else:
        print(account + ': ' + password)

print('---')
print(add_bullets('Lists of animals\nLists of aquarium life\nLists of cultivars'))
print('---')
table_data = [
    ['apples', 'oranges', 'cherries', 'banana'],
    ['Alice', 'Bob', 'Carol', 'David'],
    ['dogs', 'cats', 'moose', 'goose'],
]
print_table(table_data)
