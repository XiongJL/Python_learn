class_mates = ['小王', '王五', '小丽']
print(class_mates)
# len() 输出长度
print(len(class_mates))
# 用索引来访问list中每一个位置的元素，记得索引是从0开始的
print('第二个人是', class_mates[1])
# 索引-1值最后一个元素
print('倒数第二个是', class_mates[-2])
# list 可变，元素追加到末尾
class_mates.append('ll')
print('追加末尾一个元素，ll', class_mates)
# 要删除并去除list末尾的元素，用pop()方法
print('pop取出最后一个元素', class_mates.pop())
print('剩余元素', class_mates)
# 替换
class_mates[0] = '美丽替换老王'
print('元素替换使用下标', class_mates)
