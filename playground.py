

"""
"""
from dotenv import load_dotenv

import os

from sqlalchemy import create_engine,text,Column,Integer,String
from sqlalchemy.orm import DeclarativeBase,sessionmaker
# Get the url from env file

load_dotenv()
DATABASE_URL=os.getenv("DATABASE_URL")

print(f"Database URL: {DATABASE_URL}")

# create an engine: the road to the database
engine=create_engine(DATABASE_URL)

with engine.connect() as conn:
    version = conn.execute(text("SELECT version()")).scalar()
    print(f"Connected to the version of PostgreSQL: {version.split(',')[0]}")


class Base(DeclarativeBase):
    pass

class StudentDB(Base):
    __tablename__="student_records"
    id = Column(String, primary_key=True)
    name=Column(String(50),nullable=False)
    age=Column(Integer,nullable=False)
    course=Column(String(50),nullable=False)
    marks=Column(Integer,nullable=False)
    email=Column(String(50),nullable=False,unique=True)

#bind=engine -> every session travels to this road
Base.metadata.create_all(bind=engine)
print("Table created Successfully!")

#Step 4: Session = One Visit, Open, do work, commit, close
SessionLocal=sessionmaker(bind=engine)

db=SessionLocal()

if db.get(StudentDB,"S001") is None:
    db.add(StudentDB(id="S001",name="Aarav Sharma",age=25,course="Computer Science",marks=80,email="Aarav@example.com"))
db.commit()

# Read it back

# for i in db.query(StudentDB).all():
#     print(i.id, i.name, i.age,i.marks,i.course,i.email)


aarav=db.get(StudentDB,"S001")
aarav.marks=90
db.commit()