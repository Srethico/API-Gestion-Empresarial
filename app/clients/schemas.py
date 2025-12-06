from pydantic import BaseModel
from typing import Optional
from pydantic import EmailStr
from pydantic import validator

class ClientBase(BaseModel):
    name: str
    email: EmailStr
    phone: str = None
    address: Optional[str] = None
    @validator('phone')
    def validate_phone(cls, v):
        if v and not v.isdigit():
            raise ValueError('El teléfono debe contener solo números')
        if v and len(v) < 10:
            raise ValueError('El teléfono debe tener al menos 10 dígitos')
        return v

    model_config = {
    "from_attributes": True
}

class ClientCreate(ClientBase):
    pass

class ClientUpdate(BaseModel):
    name: Optional[str] = None
    email: Optional[str] = None
    phone: Optional[str] = None
    address: Optional[str] = None

class ClientResponse(ClientBase):
    id: int
    is_active: bool

    class Config:
        from_attributes = True
