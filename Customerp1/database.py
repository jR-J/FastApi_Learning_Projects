from sqlalchemy.orm import sessionmaker, declarative_base
from sqlalchemy import create_engine

DATABASE_URL = "sqlite:///./test.db" 
engine = create_engine()
sessionlocal = sessionmaker(bind=engine, autocomit=False, autoflush=False)
Base = declarative_base()

def get_db():
    db = sessionlocal()
    try:
        yield db
    finally:
        db.close()

        