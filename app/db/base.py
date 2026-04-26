from sqlmodel import SQLModel, create_engine, Session
from app.core.config import config

engine = create_engine(
    config.database_url,
    echo=config.debug,
)

def get_session():
    with Session(engine) as session:
        yield session

def create_db_and_tables():
    SQLModel.metadata.create_all(engine)