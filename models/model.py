from config.database import Base 
from sqlalchemy import Column,String,Integer

class Student(Base):

    __tablename__ = "student"

    id = Column(Integer,primary_key=True,nullable=False,index=True)
    school = Column(String,nullable=False)
    sex = Column(String, nullable=False)
    age = Column(Integer,nullable= False)
    famsize = Column(String, nullable=False)
    Pstatus = Column(String, nullable= False)
    Medu = Column(Integer, nullable = False)
    Fedu = Column(Integer, nullable= False)
    reason = Column(String, nullable= False)
    guardian = Column(String, nullable= False)
    traveltime = Column(Integer, nullable= False)
    studytime = Column(Integer, nullable= False)
    failures = Column(Integer, nullable= False)
    schoolsup = Column (String, nullable= False)
    famsup = Column(String,nullable= False)
    paid = Column(String, nullable= False)
    activities = Column(String, nullable= False)
    nursery = Column(String, nullable= False)
    romantic = Column(String, nullable= False)
    famrel = Column(Integer, nullable= False)
    goout = Column(Integer, nullable= False)
    Dalc = Column(Integer, nullable= False)
    Walc = Column(Integer, nullable= False)
    health = Column(Integer, nullable= False)
    absences = Column(Integer, nullable= False)
    G1 = Column(Integer, nullable= False)
    G2 = Column(Integer, nullable= False)
    G3 = Column(Integer, nullable= False)

    