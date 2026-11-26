from week1.storage import save_record , load_record

def test_save_and_load(tmp_path):
    record = {'数学':10,
             '英语':20}
    filename = tmp_path / 'records.json'
    save_record(record,filename)
    result = load_record(filename)
    assert result == record


def test_miss_record(tmp_path):
    filename = tmp_path / "miss.json"
    record = load_record(filename)
    assert record == []



