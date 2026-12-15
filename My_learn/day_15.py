#设计一个生成随机验证码的函数，验证码由数字和英文大小写字母构成，长度可以通过参数设置。
# import random 
# def yzm(long):
#     yzm = []
#     for _ in range(long):
#         m = [chr(i) for i in range(48,58)] + [chr(i) for i in range(65,91)] + [chr(i) for i in range(97,123)]
#         zm = random.choice(m)
#         yzm.append(zm)
#     return yzm
# l = int(input('请输入长度'))
# y = yzm(l)
# print(f'生成的随机验证码为',end=' ')
# for _ in range(len(y)):
#     print(y[_],end='')

#假设样本数据保存一个列表中，设计计算样本数据描述性统计信息的函数。描述性统计信息通常包括：算术平均值、中位数、极差（最大值和最小值的差）、方差、标准差、变异系数等，计算公式如下所示。

# stati = [43,652,141,564,645,432,33,662,11,534,66,88]

# def sample_mean(list):
#     return sum(list)/len(list)

# def sample_variance(list):
#     x_hat = sample_mean(list)
#     gd = [(i - x_hat)**2 for i in list]
#     return sum(gd)/(len(list)-1)


# def sample_standard_deviation(list):
#     gd = sample_variance(list)
#     return gd**0.5


# def coefficient_of_sample_variation(list):
#     gd1 = sample_standard_deviation(list)
#     gd2 = sample_mean(list)
#     return gd1/gd2


# def describe(data):
#     """输出描述性统计信息"""
#     print(f'均值: {sample_mean(data):.2f}')
#     print(f'方差: {sample_variance(data):.2f}')
#     print(f'标准差: {sample_standard_deviation(data):.2f}')
#     print(f'变异系数: {coefficient_of_sample_variation(data):.2f}')

# describe(stati)

