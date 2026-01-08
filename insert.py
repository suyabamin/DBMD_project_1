
import mysql.connector as MyConn

mydb = MyConn.connect(
    host="localhost",
    user="root",
    password="Sa205158@#",
    database="Hotel_booking_mt1"
)

cursor = mydb.cursor()

tables = [

"""
CREATE TABLE users (
    user_id INT PRIMARY KEY AUTO_INCREMENT,
    full_name VARCHAR(100),
    email VARCHAR(100) UNIQUE,
    phone VARCHAR(20),
    password_hash VARCHAR(255),
    role ENUM('user','admin'),
    status ENUM('active','banned') DEFAULT 'active',
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP
)
""",

"""
CREATE TABLE rooms (
    room_id INT PRIMARY KEY AUTO_INCREMENT,
    room_number VARCHAR(20) UNIQUE,
    room_type VARCHAR(50),
    price_per_night DECIMAL(10,2),
    capacity INT,
    description TEXT,
    status ENUM('available','booked','maintenance') DEFAULT 'available'
)
""",

"""
CREATE TABLE features (
    feature_id INT PRIMARY KEY AUTO_INCREMENT,
    feature_name VARCHAR(100)
)
""",

"""
CREATE TABLE room_feature_map (
    id INT PRIMARY KEY AUTO_INCREMENT,
    room_id INT,
    feature_id INT,
    FOREIGN KEY (room_id) REFERENCES rooms(room_id),
    FOREIGN KEY (feature_id) REFERENCES features(feature_id)
)
""",

"""
CREATE TABLE services (
    service_id INT PRIMARY KEY AUTO_INCREMENT,
    service_name VARCHAR(100),
    service_price DECIMAL(10,2)
)
""",

"""
CREATE TABLE room_service_map (
    id INT PRIMARY KEY AUTO_INCREMENT,
    room_id INT,
    service_id INT,
    FOREIGN KEY (room_id) REFERENCES rooms(room_id),
    FOREIGN KEY (service_id) REFERENCES services(service_id)
)
""",

"""
CREATE TABLE bookings (
    booking_id INT PRIMARY KEY AUTO_INCREMENT,
    user_id INT,
    room_id INT,
    check_in DATE,
    check_out DATE,
    booking_status ENUM('pending','confirmed','cancelled','completed'),
    total_amount DECIMAL(10,2),
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (user_id) REFERENCES users(user_id),
    FOREIGN KEY (room_id) REFERENCES rooms(room_id)
)
""",

"""
CREATE TABLE payments (
    payment_id INT PRIMARY KEY AUTO_INCREMENT,
    booking_id INT,
    transaction_id VARCHAR(100),
    amount DECIMAL(10,2),
    payment_status ENUM('success','failed','pending'),
    payment_date DATETIME DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (booking_id) REFERENCES bookings(booking_id)
)
""",

"""
CREATE TABLE refunds (
    refund_id INT PRIMARY KEY AUTO_INCREMENT,
    booking_id INT,
    amount DECIMAL(10,2),
    reason TEXT,
    refund_date DATETIME DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (booking_id) REFERENCES bookings(booking_id)
)
""",

"""
CREATE TABLE reviews (
    review_id INT PRIMARY KEY AUTO_INCREMENT,
    user_id INT,
    room_id INT,
    rating INT CHECK (rating BETWEEN 1 AND 5),
    comment TEXT,
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (user_id) REFERENCES users(user_id),
    FOREIGN KEY (room_id) REFERENCES rooms(room_id)
)
""",

"""
CREATE TABLE invoices (
    invoice_id INT PRIMARY KEY AUTO_INCREMENT,
    booking_id INT,
    invoice_number VARCHAR(100),
    invoice_date DATETIME DEFAULT CURRENT_TIMESTAMP,
    total_amount DECIMAL(10,2),
    FOREIGN KEY (booking_id) REFERENCES bookings(booking_id)
)
""",

"""
CREATE TABLE website_settings (
    setting_id INT PRIMARY KEY AUTO_INCREMENT,
    is_shutdown BOOLEAN,
    message TEXT
)
"""
]

for table in tables:
    cursor.execute(table)

mydb.commit()
print("✅ All tables created successfully")






import mysql.connector as MyConn 

mydb=MyConn.connect(host="localhost",user="root",password="Sa205158@#",database="Hotel_booking_mt1")

db_cursor=mydb.cursor()
db_cursor.execute("show tables")

for i in db_cursor:
    print(i)
