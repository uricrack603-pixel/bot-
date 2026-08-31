from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base
#postgress
DATABASE_URL = "sqlite//finanzas.db"
engine = create_engine(
    DATABASE_URL, connect_args={"chech_same_thread": False}

)
SessionLocal=sessionmaker