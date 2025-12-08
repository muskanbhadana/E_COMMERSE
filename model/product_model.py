from database import Base
from sqlalchemy.orm import relationship
from sqlalchemy import Integer,String,Column,Table,ForeignKey,DateTime
# ,ForeignKey
####################################################################################################
from datetime import datetime
product_category=Table(
    "product_category",
    Base.metadata,
    Column("product_id",Integer,ForeignKey("product.id"),nullable=False),
    Column("category_id",Integer,ForeignKey("category.id"),nullable=False)
    
)
####################################################################################################

class Product(Base):
    __tablename__="product"
    id=Column(Integer,primary_key=True)
    product_name=Column(String,nullable=False,unique=True)
    selling_price=Column(Integer,nullable=False)
    MRP=Column(Integer,nullable=False)
    discount=Column(Integer,nullable=True)
    stock_quantity=Column(Integer,nullable=False)
    created_at=Column(DateTime,default=datetime.utcnow())
    
    categories=relationship("Category",secondary=product_category,back_populates="products")
    
    
    manufacturer_id=Column(Integer,ForeignKey("manufacturer.id",ondelete="CASCADE"),nullable=False)
    manufacturer=relationship("Manufacturer",back_populates="products")
    orders=relationship("Order",back_populates="products")
    