from .database import Base
from sqlalchemy import Column , String , Boolean , Integer , Numeric , DateTime , Text , func



class User(Base):
    __tablename__ = 'User_data'
    
    id = Column(Integer , primary_key= True , index= True)
    email = Column(String , unique= True , nullable= False)
    full_name = Column(String , nullable= False)
    hased_password = Column(String, nullable= False)
    is_active = Column(Boolean , default= False)
    is_admin = Column(Boolean , default= False)
    
    
    
class Product(Base):
    __tablename__ = 'product_table'
    
    id = Column(Integer , primary_key= True , index= True)
    name = Column(String(200) , nullable= False)
    description = Column(Text , nullable= True)
    price = Column(Numeric(10,2) , nullable= False)
    stock_qty = Column(Integer , nullable= False)
    is_active = Column(Boolean , default= True)
    sku = Column(String , unique= True , nullable= False)
    is_create = Column(DateTime(timezone=True),server_default= func.now())
    update_by = Column(DateTime(timezone= True) ,onupdate = func.now())