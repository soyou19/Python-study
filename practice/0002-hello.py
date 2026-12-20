# 第 02 课：会对话的小程序
# 运行方式：在保存此文件的文件夹中执行  python practice/0002-hello.py
# 运行后，按提示输入名字和年龄，再按回车。

print('你叫什么名字？')
myName = input()
print('很高兴认识你，' + myName)
print('你的名字有：')
print(len(myName))

print('你今年几岁？')
myAge = input()
nextAge = int(myAge) + 1
print('明年你就 ' + str(nextAge) + ' 岁了。')
