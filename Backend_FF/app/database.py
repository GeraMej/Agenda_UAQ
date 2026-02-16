from  sqlalchemy import create_engine
from sqlalchemy.orm  import sessionmaker, declarative_base
import os

DB_USER = os.getenv("DB_USER", "root")
DB_PASS = os.getenv("DB_PASS", "")
DB_HOST = os.getenv("DB_HOST", "127.0.0.1") #checar en que puesto se correra o cambiarlo a este
DB_NAME = os.getenv("DB_NAME", "agenda_uaq")

DATABASE_URL = f"mysql+pymysql://{DB_USER}:{DB_PASS}@{DB_HOST}/{DB_NAME}?charset=utf8mb4"

engine = create_engine(DATABASE_URL, pool_pre_ping=True)
SessionLocal = sessionmaker(bin=engine, autoflush=False, autocommit=False)

Base = declarative_base()