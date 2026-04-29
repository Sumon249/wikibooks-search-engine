from pathlib import Path
from db.base import Base
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
import db.models

DB_PATH = Path(__file__).parent.parent.parent.parent / "data" / "wikibooks.db"

engine = create_engine(
    f"sqlite+pysqlite:///{DB_PATH}",
    echo=False,
    future=True,
    connect_args={"check_same_thread": False},
)

SessionLocal = sessionmaker(engine)

Base.metadata.create_all(engine)