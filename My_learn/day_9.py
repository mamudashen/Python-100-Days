# list1 = [1,2,3,4,1,2,3,4,5,6,7,8]
# list1.remove(8)
# print(list1)

#双色球
import random
# r1 = [random.randrange(33)+1 for i in range(6)]
# r2 = [random.randrange(16)+1]
# r = [r1 , r2]
# print(f"这期的双色球随机数是红色{r[0]}，蓝色{r[1]}")
red_ball = list(range(1,33))
blue_ball = list(range(1,17))
select =[]
for _ in range(6):
    ran = random.randrange(len(red_ball))
    select.append(red_ball.pop(ran))

ran_2 = random.randrange(len(blue_ball))
select.append(blue_ball.pop(ran_2))
# print(f"这期的双色球随机数是红色{select[:6]}，蓝色{select[6]}")
i = 0
for ball in select:
    i += 1
    if i != 7:
        print(f'\033[31m{ball}\033[0m' , end=' ')
    else:
        print(f'\033[34m{ball}\033[0m' , end=' ')
     

