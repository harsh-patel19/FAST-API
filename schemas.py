from pydantic import BaseModel
from typing import Optional


class SignUpModel(BaseModel):
    id : Optional[int]
    username : str
    email: str
    password : str
    is_staff : Optional[bool]
    is_active : Optional[bool]

    class Config:
        orm_mode = True
        schema_extra = {
            'example': {
                "username":"Harsh",
                "email":"Harsh@gmail.com",
                "password":"Harsh",
                "is_staff":False,
                "is_active":True
            }
        }



class Settings(BaseModel):
    authjwt_secret_key:str='5115e4c2b66a56f21fa5fef076c5cc53d7ec81f40f5b5a16e3f0ee8fdfb38081'


class LoginModel(BaseModel):
    username:str
    password:str


class OrderModel(BaseModel):
    id: Optional[int] = None
    quantity: int
    order_status: str = "PENDING"
    pizza_size: str = "SMALL"
    user_id: int

    class Config:
        orm_mode = True
        schema_extra = {
            "example": {
                "quantity": 2,
                "order_status": "PENDING",
                "pizza_size": "LARGE",
                "user_id": 1
            }
        }
