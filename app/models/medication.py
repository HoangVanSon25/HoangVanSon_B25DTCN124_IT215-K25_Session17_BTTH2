from sqlalchemy import Column, Integer, String
from sqlalchemy.orm import relationship
from database import Base
from models.association import association_table


class Medication(Base):
    __tablename__ = "medications_table"

    id = Column(Integer, primary_key=True, autoincrement=True)
    name = Column(String(100), nullable=False)
    patients = relationship(
        "Patient", secondary=association_table, back_populates="medications")
