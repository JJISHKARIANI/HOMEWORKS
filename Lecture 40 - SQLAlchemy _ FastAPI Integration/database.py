from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from models.book import  Base




engine = create_engine("postgresql+psycopg2://postgres:JABA2002@localhost:5432/homework")
SessionLocal = sessionmaker(bind=engine)


def init_db():
    Base.metadata.create_all(bind=engine)


def get_db():
    
    db = SessionLocal()

    try:
        yield db
    finally:
        db.close()    
