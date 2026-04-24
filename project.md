---
name: j2me-web-portal 项目概览
description: Nokia J2ME 游戏站技术选型、目录结构、启动方式、扩展要点
type: project
---

# j2me-web-portal

## 技术选型

| 层 | 技术 |
|----|------|
| 后端 | Python FastAPI + uvicorn |
| 游戏目录 | 内存扫描（startup 时扫 GAMES_DIR/*.jar） |
| 前端目录页 | 原生 HTML/CSS/JS（无框架） |
| 模拟器 | freej2me-web（zb3/freej2me-web，CheerpJ 驱动） |
| Java 运行时 | CheerpJ（CDN：cjrtnc.leaningtech.com，非商业免费） |

## 目录结构

```
j2me-web-portal/
├── backend/
│   ├── main.py          # FastAPI 应用
│   └── requirements.txt
├── emulator/            # git clone zb3/freej2me-web
│   └── web/             # 静态文件，挂载到 /emulator/
│       ├── run.html     # 游戏播放器（freej2me-web 自带）
│       ├── freej2me-web.jar
│       ├── init.zip
│       ├── libjs/ libmedia/ libmidi/ src/
│       └── jar/         # 测试用游戏 JAR（少量）
├── frontend/
│   └── index.html       # 游戏目录页
├── start.ps1            # Windows 启动脚本
└── MEMORY.md
```

## 启动方式（Windows 开发）

```powershell
# 默认（使用 emulator/web/jar/ 里的游戏）
.\start.ps1

# 指向完整 3159 款游戏库（无需复制文件）
$env:GAMES_DIR = "E:\BaiduNetdiskDownload\触摸屏通用版(360x640) 共3159款\触摸屏通用版(360x640) 共3159款"
.\start.ps1
```

访问：http://localhost:8080

## 核心路由逻辑

- `GET /api/games?q=&page=&size=` → 游戏目录 JSON
- `GET /emulator/jar/{filename}` → 从 GAMES_DIR 动态提供 JAR（优先级高于静态挂载）
- `GET /emulator/*` → StaticFiles 挂载 emulator/web/
- `GET /` → frontend/index.html

**Why:** `/emulator/jar/{filename}` 路由必须在 `app.mount("/emulator", ...)` 之前注册，FastAPI 按注册顺序匹配，显式路由优先级高于 Mount。

## 生产部署（Ubuntu）

```bash
# 将游戏目录软链到 emulator/web/jar/（无需复制文件）
ln -s /path/to/games emulator/web/jar

# 或用环境变量
GAMES_DIR=/path/to/games uvicorn backend.main:app --host 0.0.0.0 --port 8080
```

## 已知限制

- CheerpJ 要求用户浏览器能访问 cjrtnc.leaningtech.com（CDN）
- 游戏兼容率取决于 freej2me 对该游戏 API 的支持，实测后知道
- 当前目录页仅支持按名称搜索，无分类/截图
