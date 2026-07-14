from sqlalchemy import Column, Integer, String, Date, ForeignKey
from sqlalchemy.orm import relationship
from database import Base


class Insurance(Base):
    __tablename__ = "insurances_table"

    id = Column(Integer, primary_key=True, autoincrement=True)
    insurance_number = Column(String(100), nullable=False, unique=True)
    expiry_date = Column(Date, nullable=False)
    patient_id = Column(Integer, ForeignKey(
        "patients_table.id", ondelete="CASCADE"), unique=True)
    patient = relationship("Patient", back_populates="insurance")
