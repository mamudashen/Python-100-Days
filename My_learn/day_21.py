# file = open(r'C:\Users\dy187\Desktop\gg.txt', 'r')
# print(file.read())
# file.close()

with open(r'C:\Users\dy187\Desktop\gg.txt', 'r+') as file:
    print(file.read())
    for line in file.readlines():
        print(line)
    file.write('我是超人')

