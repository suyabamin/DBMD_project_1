import mysql.connector as MyConn

mydb = MyConn.connect(
    host="localhost",
    user="root",
    password="Sa205158@#",
    database="Hotel_booking_mt1"
)

cursor = mydb.cursor()

# 1. Insert users
cursor.execute("""
INSERT INTO users (full_name, email, phone, password_hash, role, status) VALUES
('Admin User','admin@hotel.com','01700000000','admin123','admin','active'),
('Rahim Uddin','rahim@gmail.com','01711111111','rahim123','user','active'),
('Karim Ahmed','karim@gmail.com','01722222222','karim123','user','active')
""")

# 2. Insert rooms
cursor.execute("""
INSERT INTO rooms (room_number, room_type, price_per_night, capacity, description, status) VALUES
('101','Deluxe',3500,2,'Deluxe room with AC','available'),
('102','Premium',5000,3,'Premium sea view room','available'),
('201','Suite',8000,4,'Luxury suite room','available')
""")

# 3. Get actual room IDs
cursor.execute("SELECT room_id, room_number FROM rooms")
rooms = {room_number: room_id for room_id, room_number in cursor.fetchall()}

# 4. Insert features
cursor.execute("""
INSERT INTO features (feature_name) VALUES
('Air Conditioning'),('Balcony'),('Sea View'),('TV')
""")
cursor.execute("SELECT feature_id, feature_name FROM features")
features = {name: fid for fid, name in cursor.fetchall()}

# 5. Insert room_feature_map using actual IDs
room_feature_map_data = [
    (rooms['101'], features['Air Conditioning']),
    (rooms['101'], features['TV']),
    (rooms['102'], features['Air Conditioning']),
    (rooms['102'], features['Balcony']),
    (rooms['102'], features['Sea View']),
    (rooms['201'], features['Air Conditioning']),
    (rooms['201'], features['Balcony']),
    (rooms['201'], features['Sea View']),
    (rooms['201'], features['TV'])
]

cursor.executemany("INSERT INTO room_feature_map (room_id, feature_id) VALUES (%s,%s)", room_feature_map_data)

# 6. Similarly insert services and room_service_map
cursor.execute("""
INSERT INTO services (service_name, service_price) VALUES
('Room Service',500),('Laundry',300),('Free WiFi',0),('Breakfast',700)
""")
cursor.execute("SELECT service_id, service_name FROM services")
services = {name: sid for sid, name in cursor.fetchall()}

room_service_map_data = [
    (rooms['101'], services['Room Service']),
    (rooms['101'], services['Free WiFi']),
    (rooms['102'], services['Room Service']),
    (rooms['102'], services['Free WiFi']),
    (rooms['102'], services['Breakfast']),
    (rooms['201'], services['Room Service']),
    (rooms['201'], services['Laundry']),
    (rooms['201'], services['Free WiFi']),
    (rooms['201'], services['Breakfast'])
]

cursor.executemany("INSERT INTO room_service_map (room_id, service_id) VALUES (%s,%s)", room_service_map_data)

# 7. Commit all changes
mydb.commit()
print("✅ Seed data inserted successfully for rooms, features, services")
