#定义一个类描述数字时钟，提供走字和显示时间的功能。
# import time

# class clock:
#     def __init__(self,se,mi,ho):
#         self.se = se
#         self.mi = mi
#         self.ho = ho
#     def run(self):
#         self.se += 1
#         if self.se == 60:
#             self.se = 0
#             self.mi += 1
#             if self.mi == 60:
#                 self.mi = 0
#                 self.ho += 1
#                 if self.ho == 24:
#                     self.ho = 0
#     def show(self):
#         print(f'\r现在的时间是{self.ho}时{self.mi}分{self.se}秒',end='',flush=True)

# now = time.localtime()

# c1 = clock(now.tm_sec , now.tm_min , now.tm_hour)

# for _ in range(60):
#     c1.run()
#     c1.show()
#     time.sleep(1)


#定义一个类描述平面上的点，提供计算到另一个点距离的方法。
class point:
    def __init__(self,x,y):
        self.x = x
        self.y = y
    def distanse(self,p):
        x2 = p.x
        y2 = p.y
        dis = ((self.x-x2)**2 + (self.y-y2)**2)**0.5
        return dis 
    def __str__(self):
        return '看什么看'

p1 = point(2,3)
p2 = point(3,3)

dis = p1.distanse(p2)

print(f'两点的距离是{dis:.2f}')
print(p1)