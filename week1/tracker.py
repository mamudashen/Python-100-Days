from datetime import date

def add_record(record, subject,min):
    if not subject.strip():
        raise ValueError('学习对象不能为空')
    if  min <= 0 :
        raise ValueError('学习时间不能小于0')
    r = {'subject':subject,'min':min,'day':date.today().isoformat()}
    record.append(r)
    return record


def totle_time(record):
    caculate_dict = {}
    for rec in record:
        subject = list(caculate_dict.keys())
        if list(rec.values())[0] in subject:
            caculate_dict[list(rec.values())[0]] += list(rec.values())[1]

        else:
            caculate_dict[list(rec.values())[0]] = list(rec.values())[1]
    print('学习记录按条例如下：')
    big2small = dict(sorted(caculate_dict.items(), key=lambda item: item[1] , reverse=True))
    for key , value in big2small.items():
        print(f"学习{key}一共{value:.1f}分钟")
    sum_today = 0
    for item in record:
        if item['day'] == date.today().isoformat():
            sum_today += item['min']
    print(f"{date.today().isoformat()}:一共学习{sum_today:.1f}分钟")

    time = sum(re["min"] for re in record)
    return time

