from fastapi import APIRouter , HTTPException , Depends
from sqlalchemy.orm import Session
from typing import List

from .. import database , model, schema , auth

router = APIRouter(prefix= '/user_create' , tags=["User"])

@router.post('/register', response_model = schema.UserOut)
def register_user(user_data : schema.UserCreate , db : Session = Depends(database.get_db)):
    email_check = db.query(model.User).filter(model.User.email == user_data.email).first()
    
    if email_check :
        raise HTTPException (status_code= 400 , detail= "Email is already registered")
    
    hasedpassword = auth.hash_pass(user_data.password)
    
    new_user = model.User(
        full_name = user_data.full_name ,
        email = user_data.email,
        hased_password = hasedpassword
    )
    db.add(new_user)
    db.commit()
    db.refresh(new_user)
    return new_user


@router.get('/' , response_model= List[schema.UserOut])
def list_user(db :Session = Depends(database.get_db)):
    user = db.query(model.User).all()
    return user

@router.get('/{user_id}' ,  response_model = schema.UserOut)
def get_user_by_id(id : int , db: Session = Depends(database.get_db)):
    user_by_id = db.query(model.User).filter(model.User.id == id ).first()
    if not user_by_id :
        raise HTTPException (status_code= 404 , detail= " not found ")
    return user_by_id