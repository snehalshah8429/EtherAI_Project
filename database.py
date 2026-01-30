from sqlalchemy.orm import sessionmaker 
from sqlalchemy import create_engine

# db_url = "postgresql+psycopg2://user:password@localhost/dbname"
db_url = "postgresql://postgres:Indigo@8429@localhost:5432/employee_db"
engine = create_engine(db_url)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

