import os
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base
from dotenv import load_dotenv

load_dotenv()

# DATABASE_URL = "postgresql+psycopg2://postgres:123456@localhost:5432/inventory_db"

DATABASE_URL = (
    f"postgresql+psycopg2://{os.getenv('DB_User')}:"
    f"{os.getenv('DB_PASSWORD')}@"
    f"{os.getenv('DB_HOST')}:"
    f"{os.getenv('DB_PORT')}/"
    f"{os.getenv('DB_NAME')}"
)

engine = create_engine(DATABASE_URL)

sessionLocal = sessionmaker(autocommit = False, autoflush = False, bind = engine)

Base = declarative_base()     

def get_db():
    db = sessionLocal()
    try:
        yield db
    finally:
        db.close()
