#利用递归计算第n个斐波那契数

def ca(n):
    if n ==1 or n==2:
        return 1
    return ca(n-1)+ca(n-2)


print(ca(20))

