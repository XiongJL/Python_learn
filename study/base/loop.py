"""
    Python的循环有两种，一种是for...in循环，依次把list或tuple中的每个元素迭代出来
"""
names = ['小王', '王五', '小丽']
for name in names:
    print(name)
sums = 0
for x in [1, 2, 3, 4, 5, 6, 7, 8]:
    sums += x
print(sums)

# range() 函数，可以生成一个整数序列，再通过list()函数可以转换为list。比如range(5)生成的序列是从0开始小于5的整数
print(range(5))
print(list(range(5)))
for a in range(101):
    sums += a
print(sums)
