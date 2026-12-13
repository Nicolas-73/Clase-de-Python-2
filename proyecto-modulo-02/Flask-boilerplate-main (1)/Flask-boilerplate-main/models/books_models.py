from db import db
from sqlalchemy.orm import Mapped, mapped_column, relationship
from sqlalchemy import Integer, String, ForeignKey, Boolean, Text, DECIMAL

class BookModel (db.Model):
    __tablename__ = "books"

    id:Mapped[int] = mapped_column(Integer, primary_key=True)
    name:Mapped[str] = mapped_column(String(100), nullable=False, unique=True)
    code: Mapped[str] = mapped_column(String(7), nullable=False)
    description:Mapped[str] = mapped_column(Text, nullable=False)
    author:Mapped[str] = mapped_column(String, nullable=False)
    image:Mapped[str] = mapped_column(Text, nullable=False)
    editorial:Mapped[str] = mapped_column(String, nullable=False)
    pages:Mapped[int] = mapped_column(Integer, nullable=False)
    price:Mapped[float] = mapped_column(DECIMAL(10,4), nullable=False)
    stock:Mapped[int] = mapped_column(Integer, nullable=False)
    is_active:Mapped[bool] = mapped_column(Boolean, default=True)
    category_id:Mapped[int] = mapped_column(ForeignKey(''), nullable=False)

    categories = relationship("CategoryModel", back_populates="books")
    sale_details = relationship("SaleDetailModel", back_populates="books")

    def to_json(self):
        return {
            "id": self.id,
            "name": self.name,
            "code": self.code,
            "description": self.description,
            "image": self.image,
            "editorial": self.editorial,
            "pages": self.pages,
            "price": float(self.price),
            "stock": self.stock,
            "is_active": self.is_active,
            "category": {
                "id": self.categories.id,
                "name": self.categories.name,
                "is_active": self.categories.is_active
            }
        }