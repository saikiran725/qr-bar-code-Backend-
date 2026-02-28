from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

MYSQL_URL = "mysql+mysqlconnector://root:2002@localhost/qr_app"

engine = create_engine(MYSQL_URL)
SessionLocal = sessionmaker(bind=engine, autocommit=False, autoflush=False)
Base = declarative_base()

# ✅ ADD THIS METHOD
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
