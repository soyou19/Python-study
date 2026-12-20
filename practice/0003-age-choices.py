# 第 03 课：年龄判断器
# 运行方式：python practice/0003-age-choices.py
# 依次试 8、12、18 岁，观察程序走哪一条分支。

print('请输入年龄：')
ageText = input()
age = int(ageText)

if age < 12:
    print('儿童')
elif age < 18:
    print('青少年')
else:
    print('成年人')
