from pydantic import BaseModel, EmailStr
from typing import Optional

class CompanyBase(BaseModel):
    name: str
    nit: str
    address: Optional[str] = None
    phone: Optional[str] = None
    email: Optional[EmailStr] = None

class CompanyCreate(CompanyBase):
    pass

class CompanyUpdate(BaseModel):
    name: Optional[str] = None
    nit: Optional[str] = None
    address: Optional[str] = None
    phone: Optional[str] = None
    email: Optional[EmailStr] = None
    is_active: Optional[bool] = None

class Company(CompanyBase):
    id: int
    is_active: bool

    model_config = {
    "from_attributes": True
}
