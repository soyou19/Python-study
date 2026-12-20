# 第 14 课可运行示例：清理托盘记录，打印对齐的装箱清单
raw = ' apple , 3\nbanana, 12\npear, 7'

print('PACKING LIST'.center(14, '-'))

names = []
for line in raw.split('\n'):
    name, qty = line.split(',')
    name = name.strip().upper()
    qty = qty.strip()
    names.append(name)
    print(name.ljust(10, '.') + qty.rjust(4))

print(' / '.join(names))
