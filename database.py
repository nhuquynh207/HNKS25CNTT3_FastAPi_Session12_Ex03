from sqlalchemy.orm import declarative_base,sessionmaker
from sqlalchemy import create_engine

DB = "mysql+pymysql://root:123456@localhost:3306/shipment_db"

engine = create_engine(DB)

SessionLocal = sessionmaker(
    autoflush=False,
    bind=engine,
    autocommit = False
)

Base = declarative_base()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
        