from sqlalchemy import Table, Column, Integer, ForeignKey
from database import Base

association_table = Table(
    "patient_medication",
    Base.metadata,
    Column("patient_id", Integer, ForeignKey(
        "patients_table.id", ondelete="CASCADE"), primary_key=True),
    Column("medication_id", Integer, ForeignKey(
        "medications_table.id", ondelete="CASCADE"), primary_key=True)
)
