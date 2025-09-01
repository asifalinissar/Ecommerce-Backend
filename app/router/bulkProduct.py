from fastapi import APIRouter , Depends , HTTPException
from sqlalchemy.orm import Session
from typing import List
from .. import database , model , schema

router = APIRouter(prefix='/bulk_product' , tags=["bulkProductAdding"])



@router.post('/bulk_product_adding')
def bulk_product_add (list_Prodcut : List[schema.ProductCreate] ,db : Session = Depends(database.get_db)):
    try:
        for p in list_Prodcut:
            addnew = model.Product(
                                name = p.name,
                                description = p.description,
                                price = p.price ,
                                stock_qty = p.stock_qty,
                                sku = p.sku

            )
            db.add(addnew)
        db.commit()
        return "added sucessfully"
    except Exception as e:
        raise HTTPException (status_code= 500 , detail= f"some error occured :{e}")