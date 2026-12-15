# 学习记录的数据存储

## 数据保存在哪里

从 `week1` 目录运行 `python app.py` 时，命令行版的学习记录保存在 `data/records.json`。网页版通过 SQLite 把记录写入项目的 `data/record.db`。两种界面使用的存储分开，因此命令行版添加的记录不会自动出现在网页统计里。

## 如何导出 CSV

在 `week1` 运行 `python app.py`，进入命令行菜单后输入 `6`。程序会把当前 JSON 记录导出到 `data/records.csv`。这个文件可以用 Excel 打开。再次导出会覆盖同名 CSV 文件。

## 如何清空命令行记录

如果还需要保留历史数据，先导出 CSV，再在菜单输入 `5`。程序会询问是否确认清空，只有输入 `yes` 才会清空 `data/records.json` 中的记录。此操作不会清空网页版的 SQLite 数据库。
