from src.models.db import engine
from sqlmodel import text

def verify():
    with engine.connect() as conn:
        # Check table
        res = conn.execute(text("SELECT name FROM sqlite_master WHERE type='table' AND name='task'"))
        exists = res.fetchone() is not None
        print(f"Task table created: {exists}")

        # Check index
        res = conn.execute(text("SELECT name FROM sqlite_master WHERE type='index' AND tbl_name='task' AND name LIKE '%user_id%'"))
        idx_exists = res.fetchone() is not None
        print(f"User ID index created: {idx_exists}")

if __name__ == "__main__":
    verify()
