from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
import sqlite3

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000", "http://localhost:3001"],
    allow_methods=["*"],
    allow_headers=["*"],
)

# DB初期化
def init_db():
    conn = sqlite3.connect("game.db")
    cursor = conn.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS enemies (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT,
            hp INTEGER,
            attack INTEGER,
            negotiate_rate INTEGER
        )
    """)
    cursor.execute("SELECT COUNT(*) FROM enemies")
    if cursor.fetchone()[0] == 0:
        cursor.execute("INSERT INTO enemies (name, hp, attack, negotiate_rate) VALUES (?, ?, ?, ?)", ("鬼", 35, 10, 45))
        cursor.execute("INSERT INTO enemies (name, hp, attack, negotiate_rate) VALUES (?, ?, ?, ?)", ("天狗", 45, 12, 35))
        cursor.execute("INSERT INTO enemies (name, hp, attack, negotiate_rate) VALUES (?, ?, ?, ?)", ("河童", 30, 8, 55))
    conn.commit()
    conn.close()

init_db()

# リクエストの型定義
class EnemyCreate(BaseModel):
    name: str
    hp: int
    attack: int
    negotiate_rate: int

# 全モンスター取得
@app.get("/api/enemies")
def get_enemies():
    conn = sqlite3.connect("game.db")
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM enemies")
    rows = cursor.fetchall()
    conn.close()
    result = []
    for row in rows:
        result.append({
            "id": row[0],
            "name": row[1],
            "hp": row[2],
            "attack": row[3],
            "negotiate_rate": row[4]
        })
    return result

# モンスター1件取得
@app.get("/api/enemies/{enemy_id}")
def get_enemy(enemy_id: int):
    conn = sqlite3.connect("game.db")
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM enemies WHERE id = ?", (enemy_id,))
    row = cursor.fetchone()
    conn.close()
    if row is None:
        return {"error": "見つかりません"}
    return {
        "id": row[0],
        "name": row[1],
        "hp": row[2],
        "attack": row[3],
        "negotiate_rate": row[4]
    }

# モンスター登録
@app.post("/api/enemies")
def create_enemy(enemy: EnemyCreate):
    conn = sqlite3.connect("game.db")
    cursor = conn.cursor()
    cursor.execute(
        "INSERT INTO enemies (name, hp, attack, negotiate_rate) VALUES (?, ?, ?, ?)",
        (enemy.name, enemy.hp, enemy.attack, enemy.negotiate_rate)
    )
    conn.commit()
    new_id = cursor.lastrowid
    conn.close()
    return {
        "id": new_id,
        "name": enemy.name,
        "hp": enemy.hp,
        "attack": enemy.attack,
        "negotiate_rate": enemy.negotiate_rate
    }