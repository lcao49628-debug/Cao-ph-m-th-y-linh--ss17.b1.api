from sqlalchemy import Column, Integer, String
from sqlalchemy.orm import relationship
from database import Base


class Warehouse(Base):
    __tablename__ = "warehouses"

    id = Column(
        Integer,
        primary_key=True
    )

    warehouse_name = Column(
        String(100)
    )

    location = Column(
        String(200)
    )


    packages = relationship(
        "Package",
        back_populates="warehouse"
    )