from pydantic import BaseModel , EmailStr  

from typing import Optional
from datetime import datetime


class UserBase(BaseModel):
    email : EmailStr
    full_name : str
    
class UserCreate(UserBase):
    password : str
    
class UserOut(UserBase):
    id : int
    is_admin : bool
    is_active : bool
    
    class Config:
        from_attributes  = True
        
    
    
class ProductBase(BaseModel):
    name : str
    description : str
    price : float
    stock_qty : int
    sku : str
    
class ProductCreate(ProductBase):
    
    is_active: Optional[bool] = True 
    is_create : Optional[datetime] = None
    update_by : Optional[datetime] = None
    
class ProductOut(ProductBase):
    id : int
    is_active : Optional[bool] = True
    
    class Config:
        from_attribute = True
    
    