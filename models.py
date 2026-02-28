from sqlalchemy import Column, Integer, String, DateTime
from sqlalchemy.sql import func
from database import Base

# ----------------------------
# QR & Barcode table
# ----------------------------
class QRBarcode(Base):
    __tablename__ = "qr_barcodes"

    id = Column(Integer, primary_key=True, index=True)
    data = Column(String(255))
    qr_file = Column(String(255))
    barcode_file = Column(String(255))
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())


# ✅ ADD THIS USER MODEL
# ----------------------------
class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    username = Column(String(100), unique=True, index=True)
    password = Column(String(255))
