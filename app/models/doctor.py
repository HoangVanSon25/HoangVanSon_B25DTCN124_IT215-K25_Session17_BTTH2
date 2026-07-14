from sqlalchemy import Column, Integer, String
from sqlalchemy.orm import relationship
from database import Base


class Doctor(Base):
    __tablename__ = "doctors_table"

    id = Column(Integer, primary_key=True, autoincrement=True)
    name = Column(String(255), nullable=False)
    specialty = Column(String(255), nullable=False)

    # 1 - N: Một bác sĩ có nhiều bệnh nhân
    patients = relationship("Patient", back_populates="doctors")
