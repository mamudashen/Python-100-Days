# 学习记录工具常见问题

## 首页打不开或返回 404

在 `week1` 运行 `python -m uvicorn api:app --reload`，保持终端开着。项目首页是 `http://127.0.0.1:8000/`，接口文档是 `http://127.0.0.1:8000/docs`。`/record` 和 `/records` 不是这份项目的首页。

## DeepSeek API 密钥读不到

如果终端报 `KeyError: 'DEEPSEEK_API_KEY'`，请在运行 Python 脚本或启动 Uvicorn 的同一个 PowerShell 窗口中设置环境变量：

```powershell
$env:DEEPSEEK_API_KEY = (Read-Host "请输入 DeepSeek API 密钥").Trim()
```

如果 Uvicorn 已经在运行，先停止，再从设置了变量的窗口重新启动。若报 `401 AuthenticationError`，则检查环境变量中是否粘贴了完整且仍有效的 DeepSeek 密钥。

## pip 提示找不到旧的 Python 路径

移动或重命名虚拟环境后，`pip.exe` 可能仍然指向原来的目录。在 `week1` 可以直接用项目里的 Python 执行 pip：

```powershell
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
```
