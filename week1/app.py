from tracker import add_record , totle_time

def main():
    record = []
    add_record(record , '数学' , 60)
    add_record(record , '编程' , 30)

    time = totle_time(record)
    print('学习记录如下：')
    for i in record:
        print(f'学习{i["subject"]}{i['min']}分钟')
    print(f'一共学习{time:.1f}分钟')


if __name__ == '__main__':
    main()