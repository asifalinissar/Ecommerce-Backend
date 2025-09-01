from fastapi import FastAPI , Depends
from .database import engine , get_db 
from sqlalchemy.orm import Session
from . import model

from .router import user , product , bulkProduct

import logging

logging.basicConfig(
    level=logging.INFO ,
    format= "%(asctime)s - %(name)s - %(levelname)s - %(message)s"
)

app = FastAPI()

app.include_router(user.router)
app.include_router(product.router)
app.include_router(bulkProduct.router)




model.Base.metadata.create_all(bind = engine)


@app.get("/")
def test_db(db : Session = Depends(get_db)):
    return {"connection done successfully"}