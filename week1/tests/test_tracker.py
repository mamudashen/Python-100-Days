from tracker import add_record , totle_time

def test_add_record():
    record = []

    add_record(record, "数学",60)
    add_record(record, "英语",60)
    time = totle_time(record)
    assert time == 120