# person = {'name': '王大锤', 'age': 55, 'height': 168, 'weight': 60, 'addr': '成都市武侯区科华北路62号1栋101'}

# # 成员运算
# print('name' in person)  # True
# print('55' in person)   # False

# # 索引运算
# print(person['name'])
# print(person['addr'])
# person['age'] = 25
# person['height'] = 178
# person['tel'] = '13122334455'
# person['signature'] = '你的男朋友是一个盖世垃圾，他会踏着五彩祥云去迎娶你的闺蜜'
# print(person)

# # 循环遍历
# for key in person:
#     print(f'{key}:\t{person[key]}')

# 输入一段话，统计每个英文字母出现的次数，按出现次数从高到低输出。

# ss = str(input('请输入一段话'))
# ss_low = ss.lower()
# alpha_list = [chr(i) for i in range(97,123)]
# alpha_dict = dict()
# # for alpha in alpha_list:
# #     alpha_dict[alpha] = 0   
# alpha_dict = {alpha : 0 for alpha in alpha_list}
# for item in ss_low:
#     if item in alpha_list:
#         alpha_dict[item] += 1
# for key in alpha_list:
#     if alpha_dict[key] != 0:
#        print(f'字母{key}出现的次数是{alpha_dict[key]}')

#在一个字典中保存了股票的代码和价格，找出股价大于100元的股票并创建一个新的字典。
