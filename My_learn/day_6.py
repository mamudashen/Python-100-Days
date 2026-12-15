# sum = 0
# for i in range(1,101):
#     sum += i
# print(f'{sum = }')

#九九乘法表
# for i in range(1,10):
#     for j in range(1,10):
#         if i >= j:
#             print(f'{i}x{j}={i*j}',end = '\t')
#     print()
                   
#判断素数
# H = int(input('请输入一个整数'))
# a=0
# if H == 1:
#     print(f'{H}是素数')
# else:

#     for i in range(2,H):
#         if H % i == 0 :
#             print(f'{H}不是素数，能够被{i}整除')
#             a=1
#             break
#         else:
#             continue
#     if not a:
#         print(f'{H}是素数')



#最大公约数
# a,b = map(int,input('请输入两个数求最大公约数').split())
# if a==1 or b ==1:
#     print('最大公约数是1')
# else:
#     ma = 0
#     for i in range(2,min(a,b)+1):
#         if a%i == 0 and b%i ==0:
#             ma = i
#     if ma:
#         print(f'{a}和{b}的最大公约数是{ma}')
#     else:
#         print('最大公约数是1')

#数字游戏
import random
H = random.randrange(1,101)
time = 0
while True:
    S = int(input('请输入一个猜测'))
    time +=1
    if S > H:
        print('大了一点')
    elif S < H:
        print('小了一点')
    else:
        print(f"猜对了,一共猜了{time}次")
        break


    

        

        


    