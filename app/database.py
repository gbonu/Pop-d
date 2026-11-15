#Purpose: sets up the detabase 

from sqlalchemy import create_engine
from sqlalchemy.orm import declarative_base, sessionmaker

# SQLite database URL (stored in popd.db in root)
DATABASE_URL = "sqlite:///./popd.db"

# Engine for communication with SQLite; handling multiple requests without thread conflicts 
engine = create_engine(
    DATABASE_URL, connect_args={"check_same_thread": False}
)

# For creating database transactions
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

Base = declarative_base()

# helper to create the transaction and ensure it closes after 
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()