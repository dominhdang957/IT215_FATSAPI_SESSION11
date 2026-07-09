from database import Base
from sqlalchemy import Column,Integer,String,Double 

class SmartHomeModel(Base):
    __tablename__ = "smart_home"

    id = Column(Integer, primary_key=True,autoincrement=True)
    plan_code = Column(String(50),nullable=False,unique=True)
    plan_name = Column(String(50),nullable=False)
    device_quantity = Column(Integer,nullable=False)
    price   = Column(Double,nullable=False)
    