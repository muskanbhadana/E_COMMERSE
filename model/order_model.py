from database import Base
from sqlalchemy import Integer,String,Column,ForeignKey,DateTime,Table
from sqlalchemy.orm import relationship

####################################################################################################

# order_product=Table(
#     "order_product",
#     Base.metadata,
#     Column("order_product_id",Integer,primary_key=True),
#     Column("order_id",Integer,ForeignKey("order.id"),nullable=False),
#     Column("product_id",Integer,ForeignKey("product.id"),nullable=False)
    
# )
from datetime import datetime
####################################################################################################
class Order(Base):
    __tablename__="order"
    id=Column(Integer,primary_key=True)
    product_id=Column(Integer,ForeignKey("product.id"),nullable=False)
    product_name=Column(String,nullable=False)
    product_quantity=Column(Integer,nullable=False)
    created_at=Column(DateTime,default=datetime.utcnow())
    customer_id=Column(Integer,ForeignKey("customer.id",ondelete="CASCADE"),nullable=False)
    
    customers=relationship("Customer",back_populates="orders")
   
    products=relationship("Product",back_populates="orders")
    