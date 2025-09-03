from sqlalchemy import create_engine, String, DateTime, Text, Boolean, Float, ForeignKey, Table, Column
from sqlalchemy.orm import declarative_base, sessionmaker, Mapped, mapped_column, relationship
from datetime import datetime

# SQLite (file-based database)
engine = create_engine('sqlite:///my_new_db.db', echo=True)

# PostgreSQL
# engine = create_engine('postgresql://user:password@localhost/dbname')

# MySQL
# engine = create_engine('mysql+pymysql://user:password@localhost/dbname')

# Create declarative base
Base = declarative_base()

# Create session factory
# Session = sessionmaker(bind=engine)
# session = Session()

# ============================================================================================================
class User(Base):
    __tablename__ = 'users'
    
    id: Mapped[int] = mapped_column(primary_key=True)                                 # Primary Key (Unique) Auto Incrementing
    username: Mapped[str] = mapped_column(String(80), unique=True, nullable=False)    # Unique, Required
    email: Mapped[str] = mapped_column(String(120), unique=True, nullable=False)      # Unique, Required
    created_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)   # DateTime, timestamp when inserted into database
    is_active: Mapped[bool] = mapped_column(Boolean, default=True)                    # Boolean, sets to True (Active) when first entering in database
    

    def __repr__(self):
        return f'<User {self.username}>'

# ============================================================================================================
# One to Many Relationship

class User2(Base):
    __tablename__ = 'users2'
    
    id: Mapped[int] = mapped_column(primary_key=True)
    username: Mapped[str] = mapped_column(String(80), unique=True, nullable=False)

    # One to many relationship
    posts: Mapped[list['Post']] = relationship('Post', back_populates='author', cascade='all, delete-orphan')
    
class Post(Base):
    __tablename__ = 'posts'
    
    id: Mapped[int] = mapped_column(primary_key=True)
    title: Mapped[str] = mapped_column(String(100), nullable=False)
    content: Mapped[str] = mapped_column(Text, nullable=False)
    user_id: Mapped[int] = mapped_column(ForeignKey('users2.id'), nullable=False)

    # Many to one relationship
    author: Mapped['User2'] = relationship('User2', back_populates='posts')



# ============================================================================================================
# Many to Many Relationship

# Association Table
post_tags = Table('post_tags', Base.metadata,
    Column('post_id', ForeignKey('posts2.id'), primary_key=True),
    Column('tag_id', ForeignKey('tags.id'), primary_key=True)
)

class Post2(Base):
    __tablename__ = 'posts2'
    
    id: Mapped[int] = mapped_column(primary_key=True)
    title: Mapped[str] = mapped_column(String(100), nullable=False)
    
    # Many to many Relationship
    tags: Mapped[list['Tag']] = relationship('Tag', secondary=post_tags, back_populates='posts2')

class Tag(Base):
    __tablename__ = 'tags'

    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(String(50), unique=True, nullable=False)
    
    # Many to many Relationship
    posts2: Mapped[list['Post2']] = relationship('Post2', secondary=post_tags, back_populates='tags')

# ============================================================================================================

# Create all tables
Base.metadata.create_all(engine)

# Drop all tables (be careful!)
# Base.metadata.drop_all(engine)

# back_populates: Creates bidirectional relationship
# backref: Automatically creates reverse relationship
# lazy: Loading strategy ('select', 'joined', 'subquery', 'dynamic')
# cascade: Cascade operations ('save-update', 'merge', 'expunge', 'refresh-expire', 'delete')
