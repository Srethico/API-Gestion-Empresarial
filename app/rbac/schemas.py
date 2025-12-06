from pydantic import BaseModel

class PermissionBase(BaseModel):
    name: str

class PermissionCreate(PermissionBase):
    pass

class PermissionResponse(PermissionBase):
    id: int
    class Config:
        orm_mode = True


class RoleBase(BaseModel):
    name: str

class RoleCreate(RoleBase):
    permissions: list[int] = []

class RoleResponse(RoleBase):
    id: int
    permissions: list[PermissionResponse]
    class Config:
        orm_mode = True
