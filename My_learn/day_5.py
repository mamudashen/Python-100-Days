# x = float(input('请输入x的值'))
# if x > 1:
#     y = 3*x-5
# elif -1 <= x <= 1:
#     y = x+2
# else:
#     y = 5*x+3

# match x:
#     case _ if x > 1: y = 3*x-5
#     case _ if -1 <= x <= 1:y = x+2
#     case _ :y = x+2

# print(f'y的值是{y:.2f}')


a,b,c =map(float,input('请输入三条边的值').split())
if a+b>c and a+c>b and c+b>a:
    L = a+b+c
    p = L/2
    S = (p*(p-a)*(p-b)*(p-c))**0.5
    print(f'{L = :.2f},{S =:.2f}')
else:
    print('不满足三角形要求')