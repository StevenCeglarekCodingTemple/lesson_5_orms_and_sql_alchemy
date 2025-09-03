from sqlalchemy import String, DateTime, Text, Boolean, Float
from sqlalchemy.orm import declarative_base, Mapped, mapped_column
from datetime import datetime

Base = declarative_base()

class User(Base):
    __tablename__ = 'users'
    
    id: Mapped[int] = mapped_column(primary_key=True)                                 # Primary Key (Unique) Auto Incrementing
    username: Mapped[str] = mapped_column(String(80), unique=True, nullable=False)    # Unique, Required
    email: Mapped[str] = mapped_column(String(120), unique=True, nullable=False)      # Unique, Required
    created_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)   # DateTime, timestamp when inserted into database
    is_active: Mapped[bool] = mapped_column(Boolean, default=True)                    # Boolean, sets to True (Active) when first entering in database
    

    def __repr__(self):
        return f'<User {self.username}>'
    
# Create all tables
Base.metadata.create_all(engine)

    # CREATE TABLE users (
    # id INTEGER PRIMARY KEY AUTOINCREMENT,
    # username VARCHAR(50) NOT NULL UNIQUE,
    # email VARCHAR(500) NOT NULL UNIQUE,
    # created_at DATE DEFAULT CURRENT_DATE,
    # is_active BOOLEAN DEFAULT TRUE
    # );
    
    # Mapped[int] = mapped_column(primary_key=True): Integer primary key
    # Mapped[str] = mapped_column(String(length)): Variable-length strings
    # Mapped[str | None] = mapped_column(Text): Long text content (nullable)
    # Mapped[bool] = mapped_column(Boolean): True/False values
    # Mapped[datetime] = mapped_column(DateTime): Date and time
    # Mapped[float] = mapped_column(Float): Floating-point numbers
    # Mapped[dict] = mapped_column(JSON): JSON data
    # Mapped[bytes] = mapped_column(LargeBinary): Binary data
    
    # primary_key=True: Primary key column
    # unique=True: Unique constraint
    # nullable=False: NOT NULL constraint
    # default=value: Default value
    # index=True: Create database index
    # autoincrement=True: Auto-incrementing