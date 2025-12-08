from fastapi import HTTPException
from model.order_model import Order
from model.product_model import Product
from schema.order_schema import OrderA
# ,UpdateOrder
# from model.product_model import Product
from model.customer_model import Customer
from sqlalchemy.orm import Session 
from model.product_model import Product
####################################################################################################
# delete Order-------------------1
####################################################################################################
def delete_order(id:int,db:Session):
    delete_order_by_id=db.query(Order).filter(Order.id==id).first()
    if not delete_order_by_id:
        raise HTTPException(status_code=404,detail="not vlaid order id")
    add_product=db.query(Product).filter(Product.id==delete_order_by_id.product_id).first()
    if not add_product:
        raise HTTPException(status_code=404,detail="not valid product id ")
    add_product.stock_quantity += delete_order_by_id.product_quantity
    
    db.delete(delete_order_by_id)
    db.commit()
    return {
        "message": "Order deleted & stock restored",
        "restored_stock": add_product.stock_quantity
    }

#####################################################
# Create_Order--------------2
# ###############################################

def create_order(data: OrderA, db: Session):

    customer = db.query(Customer).filter(Customer.id == data.customer_id).first()
    if not customer:
        raise HTTPException(status_code=404, detail="Invalid customer id")

    product = db.query(Product).filter(Product.id == data.product_id).first()
    if not product:
        raise HTTPException(status_code=404, detail="Invalid product id")


    if data.product_quantity > product.stock_quantity:
        raise HTTPException(status_code=400, detail="Not enough stock")

    new_order = Order( customer_id=data.customer_id, product_name=data.product_name, product_id=data.product_id, product_quantity=data.product_quantity)

    db.add(new_order)
    product.stock_quantity -= data.product_quantity
    db.commit()
    db.refresh(new_order)
   

   
    return {
        "message": "Product created",
        "product_id":new_order.id,
        "stock_quantity": product.stock_quantity
    }
####################################################
# Get-all----------------------3
# ################################################

def get_order(id:int,db:Session):
    get_order=db.query(Order).filter(Order.id==id).first()
    if not get_order:
        raise HTTPException(status_code=404,detail="not valid order id")
    return get_order
 


###############################################
# Update_Order ------------------4
# #####################################################

# def update_order(id:int,data,db:Session):
#     update_order_by_id=db.query(Order).filter(Order.id==id).first()
#     if not update_order_by_id:
#         raise HTTPException (status_code=404,detail="not valid oder id")
#     update_data = data.dict(exclude_unset=True)
#     for key,value in update_data.items():
#         setattr(update_order_by_id,key,value)
#     db.commit()
#     db.refresh(update_order_by_id)
#     return update_order_by_id

####################################################
# get all--------------------5
# ################################################

def get_all(db: Session):
    order_all = db.query(Order).all()
    if not order_all:
        raise HTTPException(status_code=404, detail="No orders found")
    return order_all


####################################################################################################
