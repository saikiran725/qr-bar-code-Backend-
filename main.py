from fastapi import FastAPI, Form, Depends
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from sqlalchemy.orm import Session
import qrcode
import barcode
from barcode.writer import ImageWriter
import os


# DB
from database import SessionLocal
from models import QRBarcode

# Auth Router
from auth.auth_router import router as auth_router


# --------------------------------------
# CREATE APP
# --------------------------------------
app = FastAPI(
    title="QR & Barcode Generator API",
    description="Login Protected QR and Barcode System",
    version="1.0"
)


# --------------------------------------
# CORS SETTINGS (Angular Access)
# --------------------------------------
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],   # later restrict for security
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# --------------------------------------
# STATIC FILES
# --------------------------------------
app.mount("/static", StaticFiles(directory="static"), name="static")


# --------------------------------------
# INCLUDE AUTH ROUTES
# --------------------------------------
app.include_router(auth_router)


# --------------------------------------
# DB SESSION
# --------------------------------------
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


# --------------------------------------
# ROOT CHECK
# --------------------------------------
@app.get("/")
def home():
    return {"message": "Server is running ✅"}


# --------------------------------------
# GET ALL RECORDS
# --------------------------------------
@app.get("/records")
def get_all_records(db: Session = Depends(get_db)):
    return db.query(QRBarcode).all()


# --------------------------------------
# GENERATE QR + BARCODE
# --------------------------------------
@app.post("/generate")
def generate_qr_barcode(data: str = Form(...), db: Session = Depends(get_db)):

    qr_dir = "static/qr"
    barcode_dir = "static/barcodes"

    os.makedirs(qr_dir, exist_ok=True)
    os.makedirs(barcode_dir, exist_ok=True)

    qr_path = f"{qr_dir}/{data}.png"
    barcode_path = f"{barcode_dir}/{data}.png"

    # Generate QR
    qr_img = qrcode.make(data)
    qr_img.save(qr_path)

    # Generate Barcode
    code = barcode.get("code128", data, writer=ImageWriter())
    code.save(barcode_path.replace(".png", ""))

    # Save to DB
    record = QRBarcode(
        data=data,
        qr_file=qr_path,
        barcode_file=barcode_path
    )
    db.add(record)
    db.commit()

    return {
        "message": "success",
        "qr": qr_path,
        "barcode": barcode_path
    }
