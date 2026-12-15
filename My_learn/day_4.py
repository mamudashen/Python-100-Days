# 要求：输入一个圆的半径（r），计算出它的周长（ 2πr ）和面积（πr2）。
# r = float(input('输入圆的半径'))
# pi = 3.1416
# L = 2*pi*r
# S = pi*r**2
# print(f'圆的周长是{L:.1f},面积是{S:.1f}')

# import math

# L = 2*math.pi*r
# S = math.pi*r**2
# print(f'圆的周长是{L:.1f},面积是{S:.1f}')

# print(f'圆的周长是{L = :.1f},面积是{S = :.1f}')

# 输入一个 1582 年以后的年份，判断该年份是不是闰年。
r = int(input('输入年份'))
f1 = r%400
choose_1 = (f1 == 0)
choose_2 = (r%4 == 0) and (r%100 != 0)
final = choose_1 or choose_2
if final == 1: #可以写成 if final：
    print(f'{r}是闰年')

else:
     print(f'{r}不是闰年')