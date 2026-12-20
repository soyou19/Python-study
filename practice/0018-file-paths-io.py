# 第 18 课：文件路径与文本读写
# 运行方式：python practice/0018-file-paths-io.py
# 这个程序会在练习文件旁边建一个 0018_notes 文件夹，写入四行待办，再读回来。

import os

# __file__ 是这份脚本自己的路径。用它的文件夹作 base，
# 无论从哪个目录启动，文件都会放在练习文件旁边。
base = os.path.dirname(os.path.abspath(__file__))
folder = os.path.join(base, '0018_notes')
os.makedirs(folder, exist_ok=True)

path = os.path.join(folder, 'todo.txt')
print('文件名：', os.path.basename(path))
print('文件夹存在吗？', os.path.exists(folder))

# 写模式 'w'：新建（或覆盖）文件，写入三行。
with open(path, 'w', encoding='utf-8') as f:
    f.write('买牛奶\n')
    f.write('复习文件读写\n')
    f.write('散步 20 分钟\n')

# 添加模式 'a'：在末尾追加一行。
with open(path, 'a', encoding='utf-8') as f:
    f.write('给妈妈打电话\n')

# read()：把整个文件读成一个大字符串。
with open(path, encoding='utf-8') as f:
    content = f.read()

print('--- read() 读到的内容 ---')
print(content)

# readlines()：把每一行作为一个元素，放进列表。
with open(path, encoding='utf-8') as f:
    lines = f.readlines()

print('--- readlines() 读到的列表 ---')
print(lines)
print('一共有', len(lines), '行')
print('第一行去掉换行符：', lines[0].strip())
