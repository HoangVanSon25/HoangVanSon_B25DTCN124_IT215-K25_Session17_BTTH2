from sqlalchemy import Column, Integer, String, ForeignKey
from sqlalchemy.orm import relationship
from database import Base
from models.association import association_table


class Patient(Base):
    __tablename__ = "patients_table"

    id = Column(Integer, primary_key=True, autoincrement=True)
    patient_code = Column(String(100), nullable=False, unique=True)
    doctor_id = Column(Integer, ForeignKey(
        "doctors_table.id", ondelete="SET NULL"))
    doctors = relationship("Doctor", back_populates="patients")
    insurance = relationship(
        "Insurance", back_populates="patient", uselist=False)

    medications = relationship(
        "Medication", secondary=association_table, back_populates="patients")
