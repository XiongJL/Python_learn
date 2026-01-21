# 高阶函数英文叫Higher-order function
# 变量可以指向函数
a = abs
print(a)
print(a(-12))

# 函数名也是变量
# abs = 10
# print(abs)
#  abs(1) # 不能调用了
# 注：由于abs函数实际上是定义在import builtins模块中的，所以要让修改abs变量的指向在其它模块也生效，要用import builtins; builtins.abs = 10。

"""
传入函数
既然变量可以指向函数，函数的参数能接收变量，

那么一个函数就可以接收另一个函数作为参数，这种函数就称之为高阶函数。
"""


# 一个最简单的高阶函数
def add(x, y, f):
    print(f(x) + f(y))


add(-5, 6, abs)
