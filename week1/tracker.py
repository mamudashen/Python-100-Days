def add_record(record, subject,min):
    if not subject.strip():
        raise ValueError('学习对象不能为空')
    if  min <= 0 :
        raise ValueError('学习时间不能小于0')
    r = {'subject':subject,'min':min}
    record.append(r)
    return record


def totle_time(record):
    time = sum(re["min"] for re in record)
    return time

