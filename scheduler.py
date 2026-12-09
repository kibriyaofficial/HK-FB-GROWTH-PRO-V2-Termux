from datetime import datetime
from modules.database import conn

def add_job(page_id, message, run_at):
    with conn() as c:
        c.execute("INSERT INTO jobs(page_id,message,run_at,status) VALUES(?,?,?,'pending')",
                  (page_id,message,run_at))

def list_jobs():
    with conn() as c: return [dict(r) for r in c.execute("SELECT * FROM jobs ORDER BY run_at")]

def run_due_jobs(publish_func):
    now = datetime.now()
    with conn() as c:
        jobs = c.execute("SELECT * FROM jobs WHERE status='pending' ORDER BY run_at").fetchall()
        for job in jobs:
            if datetime.strptime(job["run_at"],"%Y-%m-%d %H:%M") <= now:
                try:
                    result = publish_func(job["page_id"], job["message"])
                    c.execute("UPDATE jobs SET status='published',result=? WHERE id=?",
                              (str(result),job["id"]))
                    print(f"Job {job['id']} published.")
                except Exception as e:
                    c.execute("UPDATE jobs SET status='failed',result=? WHERE id=?",(str(e),job["id"]))
                    print(f"Job {job['id']} failed: {e}")
    print("Due jobs checked.")
