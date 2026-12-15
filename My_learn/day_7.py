#斐波那契数列
# a = 1
# b = 1
# print(f'{a}',end='\t')
# print(f'{b}',end='\t')
# for _ in range(1,9):
#     a += b
#     print(f'{a}',end='\t')
#     b += a
#     print(f'{b}',end='\t')

#水仙花数
# for i in range(100,1000):
#     a = i%10
#     b = (i//10)%10
#     c = i//100
#     if a**3+b**3+c**3 == i:
#         print(f'{i}是水仙花数，{i}={a}**3+{b}**3+{c}**3')

#公鸡 5 元一只，母鸡 3 元一只，小鸡 1 元三只，用 100 块钱买一百只鸡，问公鸡、母鸡、小鸡各有多少只？
# while True:
#     for i in range(101):
#         for j in range(101):
#             for z in range(101):
#                 if i + j + z == 100 and 5*i + 3*j +1/3*z ==100:
#                     print(f'公鸡{i}只，母鸡{j}只，小鸡{z}只')
#     break

#赌博游戏
import random 
import time
money = 1000
while money :
    m = float(input('请输入下注金额'))
    a = random.randrange(1,7)
    b = random.randrange(1,7)
    sum =a+b
    sum_copy = sum
    while m:
        match sum:
            case 7 | 11 :
                money += m
                print(f'点数是{a}和{b}为{a+b}，玩家赢，还剩{money}')
                break
            case 2 | 3 |12: 
                money -= m
                print(f'点数是{a}和{b}为{a+b}，庄家赢，还剩{money}')
                break
            case 4 |5 |6 |8 |9 |10:
                while True:
                    print(f'点数是{a}和{b}为{a+b}，重新投掷')
                    time.sleep(1)
                    a = random.randrange(1,7)
                    b = random.randrange(1,7)
                    sum =a+b
                    if sum_copy == sum:
                        money += m
                        print(f'点数是{a}和{b}为{a+b},和上一次一样大,玩家赢,还剩{money}')
                        break
                    elif sum == 7:
                        money -= m
                        print(f'点数是{a}和{b}为{a+b},再次投掷点数为7,庄家赢,还剩{money}')
                        break
                break
    if not money:
        print('裤衩子输没了，拜拜')
    if not m :
        print(f"最终有{money}")
        break


    

                

            




     