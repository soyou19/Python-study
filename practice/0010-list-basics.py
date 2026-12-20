# 第 10 课 · 周末采购清单
# 运行：python 0010-list-basics.py

items = ['牛奶', '面包', '苹果', '鸡蛋']
print('第一项：' + items[0])
print('最后一项：' + items[-1])
print('一共有 ' + str(len(items)) + ' 项')
print('前两项：' + str(items[:2]))
print('有苹果吗？' + str('苹果' in items))

# 改一项、删一项，再添加和删除指定值
items[1] = '全麦面包'
del items[-1]
items.append('酸奶')
items.insert(1, '香蕉')
items.remove('苹果')
print('整理后：' + str(items))
print('香蕉的位置：' + str(items.index('香蕉')))

# 逐个查看清单
for item in items:
    print('要买：' + item)

# 把价格从小到大排好，再用增强赋值累计
prices = [18.5, 9, 27, 6.5]
prices.sort()
print('从便宜到贵：' + str(prices))
print('最贵：' + str(prices[-1]))
total = 0
for price in prices:
    total += price
print('合计：' + str(total))
