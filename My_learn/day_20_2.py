#要求：某公司有三种类型的员工，分别是部门经理、程序员和销售员。需要设计一个工资结算系统，
# 根据提供的员工信息来计算员工的月薪。其中，部门经理的月薪是固定 15000 元；
# 程序员按工作时间（以小时为单位）支付月薪，每小时 200 元；销售员的月薪由 1800 元底薪加上销售额 5% 的提成两部分构成。

class Employee:
    def __init__(self,name,initial):
        self.initial = initial
        self.name = name 
        self.money = 0
        self.salary = 0

    def settlement(self):
        self.money = self.initial + self.salary

    def __str__(self):
        return self.money

class DM(Employee):
    def __init__(self, name, initial):
        super().__init__(name, initial)
        self.salary = 15000


class Programmer(Employee):
    def __init__(self, name, initial,time):
        super().__init__(name, initial)
        self.salary = 200*time


class Saler(Employee):
    def __init__(self, name, initial,revenue):
        super().__init__(name, initial)
        self.salary = 0.05*revenue + 1800

P1 = DM('部门经理',0)
P2 = Programmer('程序员',0,200)
P3 = Saler('销售员',0,20000)

P1.settlement()    
P2.settlement()    
P3.settlement()  

for people in [P1,P2,P3]:
    print(f'{people.name}的结算工资是{people.money}')
    

