# Purpose: entry point for the cron job to check pending movies and send batch email alerts

from datetime import datetime
from app.database import SessionLocal
from app.services.checker import check_watchlist


def main():
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    db = SessionLocal()
    try:
        # runs checker in background mode (pending movies only, notifications on)
        result = check_watchlist(False, db, True)
        print(f"[{timestamp}] success (checked={result['checked']}, found={result['found']})")
    except Exception as e:
        print(f"[{timestamp}] Error running asynch checker: {e}")
    finally:
        db.close()


if __name__ == "__main__":
    main()