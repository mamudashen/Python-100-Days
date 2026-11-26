from pathlib import Path
import pandas as pd
from datetime import date
import matplotlib.pyplot as plt
filename = Path(__file__).resolve().parent/'data'/'record.csv'
'''
__file__:当前文件
Path():获取路径
.resolve():转化成绝对路径
.parent:父目录
'''
def subject_time(filename = Path(__file__).resolve().parent/'data'/'records.csv'):
    frame = pd.read_csv(filename)
    tol = {}
    for index,row in frame.iterrows():
        if row['subject'] not in tol:
            tol[row['subject']] = row['min']
        else:
            tol[row['subject']] += row['min']
    for key,value in tol.items():
        print(f"学习{key}一共学习{value:.1f}分钟")

    date_sum = frame.groupby('day')['min'].sum()
    for day , time in date_sum.items():
        print(f"{day}一共学习{time:.1f}分钟")

    today_subject = frame[frame['day'] == date.today().isoformat()]
    today_subject = today_subject.groupby('subject')['min'].sum()
    new_today_subject = today_subject.sort_values(ascending=False)
    for sub , time in new_today_subject.items():            
        print(f"今天学习{sub}{time:.1f}分钟")

    plt.rcParams['font.sans-serif'] = ['Microsoft YaHei'] # plt.rcParams 是 Matplotlib 的全局配置。这里指定使用 微软雅黑 字体，让标题、坐标轴标签等能显示中文：
    plt.rcParams['axes.unicode_minus'] = False # 让坐标轴刻度用普通的减号 - 显示负数，避免某些字体不支持默认的 Unicode 负号 −，导致负号显示成方框
    fig , ax = plt.subplots(figsize=(8,5))
    bars = ax.bar(new_today_subject.index,new_today_subject.values)
    ax.set_title('各科目学习时间')
    ax.bar_label(bars,fmt='%.0f',padding=3)
    ax.set_xlabel('科目')
    ax.set_ylabel('时间')
    fig.tight_layout()
    
    plt.savefig(f'{date.today().isoformat()}学习日志.png')
    plt.show()


    



    
subject_time()

'''
可以用
summary = frame.groupby('subject')['min'].sum()

    for subject, minutes in summary.items():
        print(f'学习{subject}一共{minutes:.1f}分钟')
        '''
    

    
