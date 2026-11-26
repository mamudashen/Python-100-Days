from tracker import add_record , totle_time
from storage import load_record , save_record ,to_csv
def main():
    # record = load_record()
    # try:
    #     subject = str(input('请输入项目'))
    #     ti = int(input('时间'))
    #     add_record(record , subject , ti)

    # except ValueError as error:
    #     print(f'输入有误：{error}')


    # time = totle_time(record)
    # print('学习记录如下：')
    # for i in record:
    #     print(f'学习{i["subject"]}{i['min']}分钟')
    # print(f'一共学习{time:.1f}分钟')

    # save_record(record)
    while True:
        func = (input("请选择功能: 1 添加记录； 2 查看记录； 3 查看累计时间； 4 退出； 5 清空记录; 6 导出记录为csv格式"))
        match func:
            case '1':
                print('添加记录')
                record = load_record()
                try:
                    subject = str(input('请输入项目'))
                    ti = int(input('时间'))
                    add_record(record , subject , ti)
                except ValueError as error:
                    print(f'输入有误：{error}')
                save_record(record)

            case '2':
                print('查看记录')
                record = load_record()
                print('学习记录如下：')
                for i in record:
                    print(f"学习{i["subject"]}{i['min']}分钟")

            case '3':
                print('查看累计时间')
                record = load_record()
                time = totle_time(record)
                print(f'一共学习{time:.1f}分钟')

            case '4':
                print('退出程序')
                break

            case '5':
                ans = input('确定清空记录吗？确定请输入yes')
                if ans == 'yes':
                    record = []
                    save_record(record)
                    print('已经清空')

            case '6':
                print('导出记录为csv格式')
                record = load_record()
                to_csv(record)
                print('已导出')

            case _:
                print('没有这个选项')




if __name__ == '__main__':
    main()