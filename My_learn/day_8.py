#将一颗色子掷6000次，统计每种点数出现的次数
import random
count = [0]*6
for _ in range(6000):
    s = random.randrange(1,7)
    count[s-1] += 1
for _ in range(6):
    print(f'点数{_ + 1}出现了{count[_]}次')