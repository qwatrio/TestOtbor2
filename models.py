from datetime import datetime
from uuid import UUID
from sqlalchemy import String, func, DateTime, ForeignKey, Integer
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column, relationship


class Base(DeclarativeBase):
    pass


class Department(Base):
    __tablename__ = "departments"
    id: Mapped[UUID] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(String(50))
    address: Mapped[str] = mapped_column(String(255))

    users: Mapped[list["User"]] = relationship(back_populates="department")
    products: Mapped[list["Product"]] = relationship(back_populates="department")


class RawMaterialType(Base):
    __tablename__ = "raw_material_types"
    id: Mapped[UUID] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(String(50))

    raw_materials: Mapped[list["RawMaterial"]] = relationship(back_populates="raw_material_type")


class AdditionType(Base):
    __tablename__ = "addition_types"
    id: Mapped[UUID] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(String(50))

    raw_materials: Mapped[list["RawMaterial"]] = relationship(back_populates="addition_type")


class RawMaterial(Base):
    __tablename__ = "raw_materials"
    id: Mapped[UUID] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(String(50))
    raw_material_type_id: Mapped[UUID] = mapped_column(ForeignKey("raw_material_types.id"))
    addition_type_id: Mapped[UUID] = mapped_column(ForeignKey("addition_types.id"))

    raw_material_type: Mapped[RawMaterialType] = relationship(back_populates="raw_materials")
    addition_type: Mapped[AdditionType] = relationship(back_populates="raw_materials")
    recipe_items: Mapped[list["RecipeItems"]] = relationship(back_populates="raw_material")

class Recipe(Base):
    __tablename__ = "recipes"
    id: Mapped[UUID] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(String(50))
    created_at: Mapped[datetime] = mapped_column(DateTime(), server_default=func.now())

    products: Mapped[list["Product"]] = relationship(back_populates="recipe")
    recipe_items:  Mapped[list["RecipeItems"]] = relationship(back_populates="recipe")


class RecipeItems(Base):
    __tablename__ = "recipe_items"
    id: Mapped[UUID] = mapped_column(primary_key=True)
    raw_material_id: Mapped[UUID] = mapped_column(ForeignKey("raw_materials.id"))
    recipe_id: Mapped[UUID] = mapped_column(ForeignKey("recipes.id"))
    quantity: Mapped[int] = mapped_column(Integer)

    recipe: Mapped[Recipe] = relationship(back_populates="recipe_items")
    raw_material: Mapped[RawMaterial] = relationship(back_populates="recipe_items")

class Role(Base):
    __tablename__ = "roles"
    id: Mapped[UUID] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(String(50))

    users: Mapped[list["User"]] = relationship(back_populates="role")


class User(Base):
    __tablename__ = "users"
    id: Mapped[UUID] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(String(50))
    phone: Mapped[str] = mapped_column(String(13))
    password: Mapped[str] = mapped_column(String(255))
    department_id: Mapped[UUID] = mapped_column(ForeignKey("departments.id"))
    role_id: Mapped[UUID] = mapped_column(ForeignKey("roles.id"))

    department: Mapped[Department] = relationship(back_populates="users")
    role: Mapped[Role] = relationship(back_populates="users")


class Product(Base):
    __tablename__ = "products"
    id: Mapped[UUID] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(String(50))
    created_at: Mapped[datetime] = mapped_column(DateTime(), server_default=func.now())

    recipe_id: Mapped[UUID] = mapped_column(ForeignKey("recipes.id"))
    department_id: Mapped[UUID] = mapped_column(ForeignKey("departments.id"))

    recipe: Mapped[Recipe] = relationship(back_populates="products")
    department: Mapped[Department] = relationship(back_populates="products")
