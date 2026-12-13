from sqlalchemy import Integer, String, DECIMAL, Enum as SQLEnum, DateTime, func, ForeignKey
from sqlalchemy.orm import Mapped, mapped_column, relationship
from db import db
from enum import Enum
from datetime import datetime

class SaleStatus(str, Enum):
    PENDING = "PENDING"
    CONFIRMED = "CONFIRMED"
    CANCELED = "CANCELED"

class SaleModel(db.Model):
    __tablename__ = "sales"

    id:Mapped[int] = mapped_column(Integer, primary_key=True)
    code:Mapped[str] = mapped_column(String(7), nullable=False)
    total:Mapped[float] = mapped_column(DECIMAL(10,4), nullable=False)
    status:Mapped[str] = mapped_column(SQLEnum(SaleStatus), default=SaleStatus.PENDING)
    created_at:Mapped[datetime] = mapped_column(DateTime, default=func.now())
    customer_id:Mapped[int] = mapped_column(ForeignKey("customers.id"), nullable=False)

    customers = relationship("CustomerModel", back_populates="sales")
    sale_details = relationship("SaleDetailModel", back_populates="sales")

    def to_json(self):
        return {
            "id": self.id,
           "code": self.code,
           "total": self.total,
           "status": self.status,
           "created_at": self.created_at,
           "customer_id": self.customer_id
       }