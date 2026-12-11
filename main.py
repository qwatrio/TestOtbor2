from uuid import UUID

from fastapi import FastAPI
from sqlalchemy import select
from db import SessionDep
from models import User, Department
from schemas import UserCreate, DepartmentCreate

app = FastAPI()


@app.get("/departments")
async def get_departments(session: SessionDep):
    query = select(Department)
    result = await session.execute(query)
    return result.scalars().all()

@app.get("/departments/{id}")
async def get_department(id: UUID, session: SessionDep):
    query = select(Department).where(Department.id == id)
    result = await session.execute(query)
    return result.scalar_one_or_none()

@app.post("/departments")
async def create_department(data: DepartmentCreate, session: SessionDep):
    department = Department(**data.model_dump())
    session.add(department)
    await session.commit()
    await session.refresh(department)
    return department