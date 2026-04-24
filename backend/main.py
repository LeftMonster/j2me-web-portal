import os
import re
from pathlib import Path
from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles

BASE_DIR = Path(__file__).parent.parent
# GAMES_DIR can be overridden via env var to point at the full game library
GAMES_DIR = Path(os.getenv("GAMES_DIR", str(BASE_DIR / "emulator" / "web" / "jar")))
EMULATOR_WEB_DIR = BASE_DIR / "emulator" / "web"
FRONTEND_DIR = BASE_DIR / "frontend"

app = FastAPI()

_catalog: list[dict] = []

def _clean_name(stem: str) -> str:
    # Strip suffix like _触摸屏通用版(360x640) or _诺基亚E62系列(320x240)
    cleaned = re.sub(r'_[^_]+通用版\([^)]+\)$', '', stem)
    return cleaned if cleaned != stem else stem

@app.on_event("startup")
async def build_catalog():
    global _catalog
    _catalog = [
        {"id": i, "name": _clean_name(j.stem), "jar": j.name}
        for i, j in enumerate(sorted(GAMES_DIR.glob("*.jar")))
    ]
    print(f"[catalog] {len(_catalog)} games loaded from {GAMES_DIR}")

@app.get("/api/games")
def list_games(q: str = "", page: int = 1, size: int = 24):
    games = _catalog
    if q:
        q_l = q.lower()
        games = [g for g in games if q_l in g["name"].lower()]
    total = len(games)
    start = (page - 1) * size
    return {"total": total, "page": page, "size": size, "games": games[start:start + size]}

# Must be defined BEFORE the /emulator static mount so this route takes priority
@app.get("/emulator/jar/{filename}")
def serve_jar(filename: str):
    path = GAMES_DIR / filename
    if not path.exists() or path.suffix.lower() != ".jar":
        raise HTTPException(status_code=404, detail="Game not found")
    return FileResponse(str(path), media_type="application/java-archive")

@app.get("/")
def root():
    return FileResponse(str(FRONTEND_DIR / "index.html"))

app.mount("/emulator", StaticFiles(directory=str(EMULATOR_WEB_DIR)), name="emulator")
