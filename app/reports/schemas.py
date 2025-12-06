# app/reports/schemas.py
from pydantic import BaseModel

class ReportBase(BaseModel):
    name: str
    description: str

class ReportCreate(ReportBase):
    pass

class Report(ReportBase):
    id: int

    model_config = {
    "from_attributes": True
}
