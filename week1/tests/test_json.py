from ..storage import save_record , load_record


record = [
    {'subject':'数学',
    'min':60},
    {'subject':'编程',
    'min':120}
]
save_record(record)

record = []

record = load_record(filename='data/records.json')
print(record)