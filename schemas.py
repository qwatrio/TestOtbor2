import uuid

from pydantic import BaseModel, UUID4


class UserCreate(BaseModel):
    id: UUID4
    name: str
    phone: str
    password: str
    department_id: UUID4
    role_id: UUID4

class DepartmentCreate(BaseModel):
    id: UUID4
    name: str
    address: str
