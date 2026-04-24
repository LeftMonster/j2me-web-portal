# 启动 J2ME 游戏站（Windows 开发模式）
# 可选：设置 GAMES_DIR 环境变量指向完整游戏库
# $env:GAMES_DIR = "E:\BaiduNetdiskDownload\触摸屏通用版(360x640) 共3159款\触摸屏通用版(360x640) 共3159款"

Set-Location $PSScriptRoot
& "D:\anaconda\Scripts\conda.exe" run -n twitchminer uvicorn backend.main:app --reload --host 0.0.0.0 --port 8090
