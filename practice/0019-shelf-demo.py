# 第 19 课：shelve 与 pprint.pformat 演示
# 运行方式：python practice/0019-shelf-demo.py
# 会在自己旁边建 0019_shelf_demo 文件夹，保存数据并重新读取。

import os
import pprint
import shelve

base = os.path.dirname(os.path.abspath(__file__))
out_dir = os.path.join(base, '0019_shelf_demo')
os.makedirs(out_dir, exist_ok=True)

shelf_path = os.path.join(out_dir, 'mydata')

# 1) 用 shelve 保存列表：像往字典里赋值一样。
with shelve.open(shelf_path) as shelf:
    shelf['cats'] = ['Zophie', 'Pooka', 'Simon']

# 2) 重新打开 shelf，取回原来的列表。
with shelve.open(shelf_path) as shelf:
    print('shelf 里取回的列表：', shelf['cats'])
    print('shelf 的键：', list(shelf.keys()))

# 3) 用 pprint.pformat 把数据变成可读的 Python 代码文本。
cats = [{'name': 'Zophie', 'desc': 'chubby'},
        {'name': 'Pooka', 'desc': 'fluffy'}]
text = pprint.pformat(cats)
print('pformat 返回的文本：')
print(text)

# 4) 把这段文本写进 myCats.py，变成一个可以 import 的模块。
module_path = os.path.join(out_dir, 'myCats.py')
with open(module_path, 'w', encoding='utf-8') as f:
    f.write('cats = ' + text + '\n')

print('已写入：', os.path.basename(module_path))
print('shelf 生成的文件：', sorted(n for n in os.listdir(out_dir) if n.startswith('mydata')))
