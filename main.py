from fastapi import FastAPI, HTTPException
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse
from pydantic import BaseModel
from typing import List, Optional
import mysql.connector
import os

# --------------------------
# MySQL Connection
# --------------------------
db = mysql.connector.connect(
    host="localhost",
    user="root",
    password="Sa205158@#",
    database="Hotel_booking_mt1"
)
cursor = db.cursor(dictionary=True)

# --------------------------
# FastAPI app
# --------------------------
app = FastAPI(title="Hotel Booking Management System API")

# --------------------------
# Static Files and HTML Templates
# --------------------------
BASE_DIR = os.path.dirname(os.path.abspath(__file__))

app.mount("/static", StaticFiles(directory="static"), name="static")

@app.get("/")
def home():
    return FileResponse(os.path.join(BASE_DIR, "templates", "index.html"))

@app.get("/index.html")
def get_index():
    return FileResponse(os.path.join(BASE_DIR, "templates", "index.html"))

@app.get("/room_detail.html")
def get_room_detail():
    return FileResponse(os.path.join(BASE_DIR, "templates", "room_detail.html"))

@app.get("/admin.html")
def get_admin():
    return FileResponse(os.path.join(BASE_DIR, "templates", "admin.html"))

# --------------------------
# Pydantic Models
# --------------------------
class User(BaseModel):
    full_name: str
    email: str
    phone: str
    password_hash: str
    role: str
    status: Optional[str] = "active"

class Room(BaseModel):
    room_number: str
    room_type: str
    price_per_night: float
    capacity: int
    description: str
    status: Optional[str] = "available"

class Booking(BaseModel):
    user_id: int
    room_id: int
    check_in: str
    check_out: str
    booking_status: str
    total_amount: float

class Payment(BaseModel):
    booking_id: int
    transaction_id: str
    amount: float
    payment_status: str

class Feature(BaseModel):
    feature_name: str

class Service(BaseModel):
    service_name: str
    service_price: float

class Review(BaseModel):
    user_id: int
    room_id: int
    rating: int
    comment: str

class Invoice(BaseModel):
    booking_id: int
    invoice_number: str
    total_amount: float

class WebsiteSettings(BaseModel):
    is_shutdown: int
    message: Optional[str] = "Website is running"

# --------------------------
# Users API
# --------------------------
@app.get("/users")
def get_users():
    cursor.execute("SELECT * FROM users")
    return cursor.fetchall()

@app.post("/users")
def create_user(user: User):
    sql = """INSERT INTO users (full_name,email,phone,password_hash,role,status)
             VALUES (%s,%s,%s,%s,%s,%s)"""
    val = (user.full_name,user.email,user.phone,user.password_hash,user.role,user.status)
    cursor.execute(sql,val)
    db.commit()
    return {"message":"User created successfully"}

@app.put("/users/{user_id}")
def update_user(user_id:int, user: User):
    sql = """UPDATE users SET full_name=%s,email=%s,phone=%s,password_hash=%s,role=%s,status=%s
             WHERE user_id=%s"""
    val = (user.full_name,user.email,user.phone,user.password_hash,user.role,user.status,user_id)
    cursor.execute(sql,val)
    db.commit()
    return {"message":"User updated successfully"}

@app.delete("/users/{user_id}")
def delete_user(user_id:int):
    cursor.execute("DELETE FROM users WHERE user_id=%s",(user_id,))
    db.commit()
    return {"message":"User deleted successfully"}

# --------------------------
# Rooms API
# --------------------------
@app.get("/rooms")
def get_rooms():
    cursor.execute("SELECT * FROM rooms")
    return cursor.fetchall()

@app.post("/rooms")
def create_room(room: Room):
    sql = """INSERT INTO rooms (room_number,room_type,price_per_night,capacity,description,status)
             VALUES (%s,%s,%s,%s,%s,%s)"""
    val = (room.room_number, room.room_type, room.price_per_night, room.capacity, room.description, room.status)
    cursor.execute(sql,val)
    db.commit()
    return {"message":"Room created successfully"}

@app.put("/rooms/{room_id}")
def update_room(room_id:int, room: Room):
    sql = """UPDATE rooms SET room_number=%s,room_type=%s,price_per_night=%s,capacity=%s,description=%s,status=%s
             WHERE room_id=%s"""
    val = (room.room_number, room.room_type, room.price_per_night, room.capacity, room.description, room.status, room_id)
    cursor.execute(sql,val)
    db.commit()
    return {"message":"Room updated successfully"}

@app.delete("/rooms/{room_id}")
def delete_room(room_id:int):
    cursor.execute("DELETE FROM rooms WHERE room_id=%s",(room_id,))
    db.commit()
    return {"message":"Room deleted successfully"}

# --------------------------
# Bookings API
# --------------------------
@app.get("/bookings")
def get_bookings():
    cursor.execute("SELECT * FROM bookings")
    return cursor.fetchall()

@app.post("/bookings")
def create_booking(booking: Booking):
    sql = """INSERT INTO bookings (user_id,room_id,check_in,check_out,booking_status,total_amount)
             VALUES (%s,%s,%s,%s,%s,%s)"""
    val = (booking.user_id,booking.room_id,booking.check_in,booking.check_out,booking.booking_status,booking.total_amount)
    cursor.execute(sql,val)
    db.commit()
    return {"message":"Booking created successfully"}

@app.put("/bookings/{booking_id}")
def update_booking(booking_id:int, booking: Booking):
    sql = """UPDATE bookings SET user_id=%s,room_id=%s,check_in=%s,check_out=%s,booking_status=%s,total_amount=%s
             WHERE booking_id=%s"""
    val = (booking.user_id,booking.room_id,booking.check_in,booking.check_out,booking.booking_status,booking.total_amount,booking_id)
    cursor.execute(sql,val)
    db.commit()
    return {"message":"Booking updated successfully"}

@app.delete("/bookings/{booking_id}")
def delete_booking(booking_id:int):
    cursor.execute("DELETE FROM bookings WHERE booking_id=%s",(booking_id,))
    db.commit()
    return {"message":"Booking deleted successfully"}

# --------------------------
# Payments API
# --------------------------
@app.get("/payments")
def get_payments():
    cursor.execute("SELECT * FROM payments")
    return cursor.fetchall()

@app.post("/payments")
def create_payment(payment: Payment):
    sql = """INSERT INTO payments (booking_id,transaction_id,amount,payment_status)
             VALUES (%s,%s,%s,%s)"""
    val = (payment.booking_id,payment.transaction_id,payment.amount,payment.payment_status)
    cursor.execute(sql,val)
    db.commit()
    return {"message":"Payment recorded successfully"}

# --------------------------
# Reviews API
# --------------------------
@app.get("/reviews")
def get_reviews():
    cursor.execute("SELECT * FROM reviews")
    return cursor.fetchall()

@app.post("/reviews")
def create_review(review: Review):
    sql = """INSERT INTO reviews (user_id,room_id,rating,comment)
             VALUES (%s,%s,%s,%s)"""
    val = (review.user_id,review.room_id,review.rating,review.comment)
    cursor.execute(sql,val)
    db.commit()
    return {"message":"Review added successfully"}

# --------------------------
# Invoices API
# --------------------------
@app.get("/invoices")
def get_invoices():
    cursor.execute("SELECT * FROM invoices")
    return cursor.fetchall()

@app.post("/invoices")
def create_invoice(invoice: Invoice):
    sql = """INSERT INTO invoices (booking_id,invoice_number,total_amount)
             VALUES (%s,%s,%s)"""
    val = (invoice.booking_id,invoice.invoice_number,invoice.total_amount)
    cursor.execute(sql,val)
    db.commit()
    return {"message":"Invoice generated successfully"}

# --------------------------
# Website Settings
# --------------------------
@app.get("/website_settings")
def get_website_settings():
    cursor.execute("SELECT * FROM website_settings")
    return cursor.fetchall()

@app.put("/website_settings/{setting_id}")
def update_website_setting(setting_id:int, setting: WebsiteSettings):
    sql = "UPDATE website_settings SET is_shutdown=%s,message=%s WHERE setting_id=%s"
    val = (setting.is_shutdown, setting.message, setting_id)
    cursor.execute(sql,val)
    db.commit()
    return {"message":"Website settings updated successfully"}
