from app.database import SessionLocal
from app.services.checker import check_watchlist


def main():
    db = SessionLocal()
    try:
        check_watchlist(False, db, True)
        print("success")
    except Exception as e:
        print(f"Error running asynch checker: {e}")
    finally:
        db.close()


 
if __name__ == "__main__":
    main()