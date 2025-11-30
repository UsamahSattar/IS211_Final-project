from sqlalchemy import Column, Integer, String, Float, ForeignKey, UniqueConstraint
from sqlalchemy.orm import declarative_base, relationship
from db import engine

Base = declarative_base()

class User(Base):
    __tablename__ = "users"
    id = Column(Integer, primary_key=True)
    username = Column(String(80), unique=True, nullable=False)
    password = Column(String(255), nullable=False)  # plaintext per assignment’s note (not for real apps)
    books = relationship("Book", back_populates="owner", cascade="all, delete-orphan")

class Book(Base):
    __tablename__ = "books"
    id = Column(Integer, primary_key=True)
    isbn = Column(String(32), nullable=False)
    title = Column(String(255), nullable=False)
    author = Column(String(255), nullable=True)
    page_count = Column(Integer, nullable=True)
    avg_rating = Column(Float, nullable=True)
    thumbnail = Column(String(500), nullable=True)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    owner = relationship("User", back_populates="books")
    __table_args__ = (UniqueConstraint("user_id", "isbn", name="uq_user_isbn"),)

def init_db():
    Base.metadata.create_all(bind=engine)
