import sqlite3, os, csv
from datetime import datetime

DB = "database/growth.db"
def conn():
    os.makedirs("database", exist_ok=True)
    c = sqlite3.connect(DB); c.row_factory = sqlite3.Row
    return c

def init_db():
    with conn() as c:
        c.execute("""CREATE TABLE IF NOT EXISTS snapshots(
            id INTEGER PRIMARY KEY AUTOINCREMENT, kind TEXT, entity TEXT,
            followers INTEGER, likes INTEGER, reach INTEGER, created_at TEXT)""")
        c.execute("""CREATE TABLE IF NOT EXISTS jobs(
            id INTEGER PRIMARY KEY AUTOINCREMENT, page_id TEXT, message TEXT,
            run_at TEXT, status TEXT DEFAULT 'pending', result TEXT)""")

def save_snapshot(kind, entity, followers, likes, name=None):
    with conn() as c:
        c.execute("INSERT INTO snapshots(kind,entity,followers,likes,reach,created_at) VALUES(?,?,?,?,?,?)",
                  (kind, f"{name or ''} ({entity})", followers, likes, None, datetime.now().isoformat(timespec="seconds")))

def add_profile_snapshot(name, followers, reach):
    with conn() as c:
        c.execute("INSERT INTO snapshots(kind,entity,followers,likes,reach,created_at) VALUES(?,?,?,?,?,?)",
                  ("profile", name, followers, None, reach, datetime.now().isoformat(timespec="seconds")))

def list_snapshots(kind):
    with conn() as c:
        return [dict(r) for r in c.execute("SELECT * FROM snapshots WHERE kind=? ORDER BY id DESC LIMIT 20",(kind,))]

def export_csv():
    os.makedirs("exports", exist_ok=True)
    with conn() as c:
        rows = c.execute("SELECT * FROM snapshots ORDER BY id DESC").fetchall()
    with open("exports/growth_report.csv","w",newline="",encoding="utf-8-sig") as f:
        w=csv.writer(f); w.writerow(rows[0].keys() if rows else ["id","kind","entity","followers","likes","reach","created_at"])
        for r in rows: w.writerow(tuple(r))
