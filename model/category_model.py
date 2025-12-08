from database import Base
from sqlalchemy import Integer,String,Column,ForeignKey
from sqlalchemy.orm import relationship
from model.product_model import product_category
# CATEGORY (ONLY ONE-TO-MANY WITH PRODUCT)
####################################################################################################
class  Category(Base):
    __tablename__="category"
    id=Column(Integer,primary_key=True)
    brand=Column(String,unique=True)
    
    gender=Column(String,nullable=False)
    
    
    products=relationship("Product",secondary=product_category,back_populates="categories")



