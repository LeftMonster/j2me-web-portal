# J2ME Web Portal

在浏览器里玩 Nokia 功能机经典 Java 游戏的 Web 平台。

## 技术栈

| 层 | 技术 |
|----|------|
| 后端 | Python FastAPI + uvicorn |
| 模拟器 | [freej2me-web](https://github.com/zb3/freej2me-web)（CheerpJ 驱动，浏览器本地运行） |
| Java 运行时 | CheerpJ CDN（非商业免费） |
| 前端 | 原生 HTML/CSS/JS |

游戏 JAR 完全在用户浏览器内运行，服务器只做静态文件和目录 API，无游戏计算压力。

## 快速开始

### 1. 克隆（含子模块）

```bash
git clone --recurse-submodules https://github.com/LeftMonster/j2me-web-portal.git
cd j2me-web-portal
```

### 2. 安装依赖

```bash
pip install -r backend/requirements.txt
```

### 3. 放入游戏

将 `.jar` 游戏文件放入 `emulator/web/jar/` 目录，或通过环境变量指定游戏库路径（推荐，无需复制文件）：

```bash
# Linux/Mac
export GAMES_DIR=/path/to/your/games

# Windows PowerShell
$env:GAMES_DIR = "D:\games\j2me"
```

### 4. 启动

```bash
# Linux/Mac
uvicorn backend.main:app --host 0.0.0.0 --port 8090

# Windows
.\start.ps1
```

打开浏览器访问 `http://localhost:8090`

## 目录结构

```
j2me-web-portal/
├── backend/
│   ├── main.py          # FastAPI：目录 API + JAR 路由
│   └── requirements.txt
├── emulator/            # git submodule → zb3/freej2me-web
│   └── web/
│       ├── run.html     # 游戏播放器
│       ├── freej2me-web.jar
│       └── jar/         # 游戏 JAR 目录（gitignored）
├── frontend/
│   └── index.html       # 游戏目录页
└── start.ps1            # Windows 启动脚本
```

## API

| 路由 | 说明 |
|------|------|
| `GET /` | 游戏目录页 |
| `GET /api/games?q=&page=&size=` | 游戏列表 JSON |
| `GET /emulator/run.html?jar=NAME.jar&mobile=1` | 游戏播放页 |

## 游戏操作键位

播放页左侧为数字键盘，右侧为方向键 + 软键，支持鼠标点击和触屏。  
物理键盘方向键 / F1、F2（左右软键）/ Enter（确认）/ Escape（返回）同样有效。

## 生产部署（Ubuntu）

```bash
# 软链接游戏目录，无需复制文件
ln -s /path/to/games emulator/web/jar

# 或用环境变量
GAMES_DIR=/path/to/games uvicorn backend.main:app --host 0.0.0.0 --port 8090
```

## 注意事项

- 游戏兼容性取决于 freej2me 对该游戏 API 的支持
- CheerpJ 需要用户浏览器能访问 `cjrtnc.leaningtech.com`
- 仅用于个人非商业用途
