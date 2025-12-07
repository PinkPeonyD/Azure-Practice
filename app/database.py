import os
from urllib.parse import quote_plus

from dotenv import load_dotenv
from sqlalchemy import create_engine
from sqlalchemy.orm import declarative_base, sessionmaker

load_dotenv()

conn_str = os.environ.get("AZURE_SQL_CONNECTION_STRING")
if not conn_str:
    raise RuntimeError("AZURE_SQL_CONNECTION_STRING is missing in .env")

encoded = quote_plus(conn_str)
engine = create_engine(f"mssql+pyodbc:///?odbc_connect={encoded}", future=True)
SessionLocal = sessionmaker(bind=engine, autoflush=False, autocommit=False, future=True)

Base = declarative_base()


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
