from sqlalchemy import create_engine, String, DateTime, Text, Boolean, Float, ForeignKey, Integer, Table, Column
from sqlalchemy.orm import declarative_base, sessionmaker, relationship, Mapped, mapped_column
from datetime import datetime, timedelta

# TODO: Create engine and base
# TODO: Create session

# Create engine and base
engine = create_engine('sqlite:///assignments.db', echo=True)
Base = declarative_base()

# Create session
Session = sessionmaker(bind=engine)
session = Session()

# TODO: Create a simple Student model with these fields:
# - id (primary key)
# - first_name (string, required)
# - last_name (string, required)
# - student_id (string, unique, required)
# - enrollment_date (datetime, default to current time)
# - is_active (boolean, default to True)

# Add the table to the db

class Student(Base):
    __tablename__ = 'students'
    
    id: Mapped[int] = mapped_column(primary_key=True)
    first_name: Mapped[str] = mapped_column(String(55), nullable=False)
    last_name: Mapped[str] = mapped_column(String(55), nullable=False)
    student_id: Mapped[str] = mapped_column(String(20), unique=True, nullable=False)
    enrollment_date: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)
    is_active: Mapped[bool] = mapped_column(Boolean, default=True)

    
class Department(Base):
    __tablename__ = 'departments'
    
    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(String(55), nullable=False)
    location: Mapped[str] = mapped_column(String(100), nullable=True)
    
    courses: Mapped[list['Course']] = relationship('Course', back_populates='department', cascade='all, delete-orphan')
    
course_instructors = Table('course_instructors', Base.metadata,
    Column('course_id', ForeignKey('courses.id'), primary_key=True), 
    Column('instructor_id', ForeignKey('instructors.id'), primary_key=True)
) 

class Course(Base):
    __tablename__ = 'courses'
    
    id: Mapped[int] = mapped_column(primary_key=True)
    code: Mapped[str] = mapped_column(String(25), unique=True, nullable=False)
    title: Mapped[str] = mapped_column(String(55), nullable=False)
    credits: Mapped[int] = mapped_column(Integer, nullable=False)
    department_id: Mapped[int] = mapped_column(ForeignKey('departments.id'), nullable=False)

    department: Mapped['Department'] = relationship('Department', back_populates='courses')
    instructors: Mapped[list['Instructor']] = relationship('Instructor', secondary=course_instructors, back_populates='courses')

class Instructor(Base):
    __tablename__ = 'instructors'
    
    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(String(55), nullable=False)
    email: Mapped[str] = mapped_column(String(55), unique=True, nullable=False)
    
    courses: Mapped[list['Course']] = relationship('Course', secondary=course_instructors, back_populates='instructors')


Base.metadata.create_all(engine)

# Base.metadata.drop_all(engine)