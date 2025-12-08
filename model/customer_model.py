from database import Base
from sqlalchemy import Integer,String,Column,DateTime,ForeignKey,LargeBinary
from sqlalchemy.orm import relationship
from datetime import datetime
####################################################################################################
class Customer(Base):
    __tablename__="customer"
    id=Column(Integer,primary_key=True)
    full_Name=Column(String(150),nullable=False)
    email=Column(String(200),nullable=False,unique=True)
    password=Column(String,nullable=False)
    address=Column(String,nullable=False)
    phone=Column(String,nullable=True)
    city=Column(String,nullable=True)
    gender=Column(String,nullable=False)
    state=Column(String,nullable=False)
    created_at=Column(DateTime,default=datetime.utcnow())
    pin_code=Column(Integer,nullable=False)
    
    
    orders=relationship("Order",back_populates="customers")
    

    profile=relationship("Profile",back_populates="customers")


    # orders=relationship("Order",back_populates="registers")
####################################################################################################
    
class Profile(Base):
    __tablename__="profile"
    id=Column(Integer,primary_key=True)
    bio=Column(String,nullable=False)
    description=Column(String,nullable=False)
   
    image=Column(LargeBinary,nullable=True)
    image_content_type=Column(String,nullable=True)
    file_name=Column(String,nullable=True)
    
    customer_id=Column(Integer,ForeignKey("customer.id",ondelete='CASCADE'),nullable=False,unique=True)
    customers=relationship("Customer",back_populates="profile",uselist=False)
    
    