from fastapi import APIRouter , Depends , HTTPException
from sqlalchemy.orm import Session
from typing import List , Optional

import logging

from .. import database , schema  , model

logger = logging.getLogger(__name__)


router = APIRouter(prefix= "/Product_func" , tags= ["Product"])


@router.post("/" , response_model = schema.ProductOut)
def create_product (input : schema.ProductCreate , db : Session = Depends(database.get_db)):
    
    check_sku = db.query(model.Product).filter(model.Product.sku == input.sku).first()
    if not check_sku:
                try :
                        new_product = model.Product(
                    
                            name = input.name,
                            description = input.description,
                            price = input.price ,
                            stock_qty = input.stock_qty,
                            sku = input.sku
                    
                        )
                        db.add(new_product)
                        db.commit()
                        db.refresh(new_product)
                        return new_product
                except Exception as e : 
                    logger.error(f"Error creating product: {e}")
                    raise HTTPException (status_code= 409 , detail= f"not found {e}")
    raise HTTPException (status_code= 400 ,  detail= 'the sku should be unique this sku is already exist')
                
    
@router.get('/', response_model = List[schema.ProductOut])
def list_product(db: Session = Depends(database.get_db)):
    try:
        list_products = db.query(model.Product).all()
        return list_products
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Some error occurred: {e}")
    


@router.put('/{id}' , response_model= schema.ProductOut)
def update_product (id : int , input : schema.ProductCreate , db: Session = Depends(database.get_db)):
    check_by_id = db.query(model.Product).filter(model.Product.id == id).first()
    if not check_by_id :
        raise HTTPException (status_code= 404 , detail= "not by id")
    
    check_by_id.name = input.name
    check_by_id.description = input.description
    check_by_id.price = input.price
    check_by_id.stock_qty = input.stock_qty 
    check_by_id.is_active = input.is_active
    db.commit()
    db.refresh(check_by_id)
    return check_by_id

@router.get('/paginated_by_page' , response_model = List[schema.ProductOut])
def show_product_by_page (page : int = 1 ,db : Session = Depends(database.get_db)):
    page_size =  5
    
    skip = (page -1) * page_size
    limit = (page_size)
    
    Product = db.query(model.Product).offset(skip).limit(limit).all()
    return Product

@router.delete('/{id}')
def delete_product_by_id (id : int , db : Session = Depends(database.get_db)):
    delete = db.query(model.Product).filter(model.Product.id == id).first()
    if not delete:
        raise HTTPException (status_code= 404 , detail= "not found")
    db.delete(delete)
    return "deleted sucessfully"

@router.get("/paginated?skip=0&limit=5", response_model=List[schema.ProductOut])
def show_product_limted(skip: int = 0, limit: int = 5, db: Session = Depends(database.get_db)):
    products = db.query(model.Product).offset(skip).limit(limit).all()
    return products

@router.get("/paginated?skip=5&limit=5" , response_model= List[schema.ProductOut])
def show_product_limted(skip : int = 5 , limit : int = 10 , db : Session = Depends(database.get_db)):
    Product = db.query(model.Product).offset(skip).limit(limit).all()
    return Product

    
    
@router.get ('/search_fixed' , response_model = List[schema.ProductOut])
def sort_product(db : Session = Depends(database.get_db)):
    product = (db.query(model.Product).filter(model.Product.name.like("%shirt%"))
    .filter(model.Product.price >= 200 , model.Product.price <= 500)).all()
    return product

@router.get('/dynamic_search' , response_model = List[schema.ProductOut])
def filter(name :  Optional[str] = None, min_price : Optional[float] = None , max_price : Optional[float] = None , db : Session = Depends(database.get_db)):
    try :
        query = db.query(model.Product)
        if name :
            query = query.filter(model.Product.name.like(f"%{name}%"))
        if min_price is not None :
            query = query.filter(model.Product.price >= min_price)
        if max_price is not None:
            query = query.filter(model.Product.price <= max_price)
            
        product = query.all()
        return product
    except Exception as e:
        raise HTTPException (status_code= 404 , detail= f"come error occured {e}")


@router.get('/{id}', response_model = schema.ProductOut)
def Product_by_id (id : int , db:Session = Depends(database.get_db)) :
    try:
        search_by_id = db.query(model.Product).filter(model.Product.id == id).first()
        if not search_by_id : 
            raise HTTPException (status_code= 404 , detail= "not found")
        return search_by_id
    except Exception as e:
        raise HTTPException (status_code= 404 , detail= "not found")
    
    
