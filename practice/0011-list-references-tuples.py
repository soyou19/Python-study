# 第 11 课 · 引用与复制实验室
# 运行：python 0011-list-references-tuples.py
import copy

print('--- 字符串：像列表一样取值 ---')
name = 'Zophie'
print(name[0], name[-2], name[0:4], len(name))
for ch in name:
    print(ch)

print('--- 元组：可取值，不可改值 ---')
point = (3, 5)
print(point[0], len(point))
letters = tuple(['a', 'b', 'c'])
back = list(letters)
print(letters)
print(back)

print('--- 两个变量，同一个列表 ---')
spam = [0, 1, 2, 3]
cheese = spam
cheese[1] = 'Hello!'
print(spam)
print(cheese)

print('--- 把列表传进函数 ---')
def add_item(items):
    items.append('新任务')

todo = ['买菜', '读书']
add_item(todo)
print(todo)

print('--- copy：平铺的列表各自独立 ---')
plan = ['牛奶', '面包']
backup = copy.copy(plan)
backup.append('鸡蛋')
print(plan)
print(backup)

print('--- copy 与 deepcopy：遇到内层列表 ---')
grid = [[1, 2], [3, 4]]
shallow = copy.copy(grid)
deep = copy.deepcopy(grid)
shallow[0].append(9)
print(grid)
print(deep)
