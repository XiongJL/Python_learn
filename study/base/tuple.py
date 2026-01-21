"""
    tuple 元组
    tuple和list非常类似，但是tuple一旦初始化就不能修改.
    因为tuple不可变，所以代码更安全。如果可能，能用tuple代替list就尽量用tuple
"""
class_mates = ('小王', '王五', '重楼')
print(class_mates)
# 关于定义一个元素
t = (1)
print("错误示范：", t)
t = (1,)
print('正确定义', t)
# tuple中保存list元素
t = ('a', 1, ['b', 'c'])
print(t)
# list可变
t[2][0] = '我改变了tuple中的list'
print(t)
