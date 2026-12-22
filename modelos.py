from datetime import datetime, timezone
import os

from dotenv import load_dotenv
from sqlalchemy import Column, DateTime, Integer, String, create_engine
from sqlalchemy.orm import declarative_base, sessionmaker

load_dotenv()

class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, autoincrement=True)
    name = Column(String(100), nullable=False)
    email = Column(String(100), unique=False, nullable=False)
    created_at = Column(DateTime, default=lambda: datetime.now(timezone.utc))

    def __repr__(self)-> str:
        return f"<User(id={self.id}, name='{self.name}', email='{self.email}', created_at='{self.created_at}')>"

    def get_engine():
        user = os.getenv("POSTGRES_USER")
        password = os.getenv("POSTGRES_PASSWORD")
        host = os.getenv("POSTGRES_HOST")
        port = os.getenv("POSTGRES_PORT")
        db_name = os.getenv("POSTGRES_DB")

        connection_string = f"postgresql://{user}:{password}@{host}:{port}/{db_name}"
        return create_engine(connection_string, echo=True)

    def get_session():
        engine = get_engine()
        Session = sessionmaker(bind=engine)
        return Session()