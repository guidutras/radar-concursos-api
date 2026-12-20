from pathlib import Path
from sqlalchemy import create_engine
from sqlalchemy.orm import declarative_base, sessionmaker

BASE_DIR = Path(__file__).resolve().parent
DATABASE_PATH = BASE_DIR / "concursos.db"

engine = create_engine(f"sqlite:///{DATABASE_PATH}")

Session = sessionmaker(bind=engine)

Base = declarative_base()