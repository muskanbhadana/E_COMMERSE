from fastapi import APIRouter, Depends ,Query
from database import get_db
from sqlalchemy.orm import Session
from controller.product_controller import create_product,delete_product
# ,search_products,get_all_product
# ,get_all_product
from schema.product_schema import ProductA,ProductUpdate,ProductSearch
# ,ProductSearch
router=APIRouter()




####################################################################################################------1
@router.post("/product")
def create_product_route(data: ProductA, db: Session = Depends(get_db)):
    return create_product(data, db)
####################################################################################################






from controller.product_controller import get_product_by_manufacturer ,product_update_by_manufacturer,search_products_controller,get_by_order_controller
####################################################################################################-----------2
@router.get("/getproduc/{manufacturer_id}t")
def manufacturere_gat_product(manufacturer_id:int,db:Session=Depends(get_db)):
    return get_product_by_manufacturer(manufacturer_id,db)
####################################################################################################----------3
@router.patch("/update_product")
def product_update_by_manufacturer_id(id:int,data:ProductUpdate,db:Session=Depends(get_db)):
    return product_update_by_manufacturer (id,data,db)




# from fastapi import Query
####################################################################################################-------------4

@router.get("/search/{id}")
def search_product(
    product_id: int | None = Query(None),
    product_name: str | None = Query(None),
    db: Session = Depends(get_db)
):
    filters = ProductSearch(
        product_id=product_id,
        product_name=product_name
    )
    return search_products_controller(filters, db)

####################################################################################################-------------5



@router.get("/get__order/{id}")
def get_by_order(
    order_by: str = Query("id", description="find your value name (default id)"),
    order_type: str = Query("desc", description="asc or desc order"),
    db: Session = Depends(get_db)
):
    return get_by_order_controller(order_by, order_type, db)


@router.delete("/delete/product/{id}")
def product_delete_bymanufacturer(id: int, db: Session = Depends(get_db)):
    return delete_product(id, db)
