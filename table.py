import mysql.connector as MyConn

# Connect to database
mydb = MyConn.connect(
    host="localhost",
    user="root",
    password="Sa205158@#",
    database="Hotel_booking_mt1"
)

cursor = mydb.cursor()

# Example: Fetch all users
cursor.execute("SELECT * FROM users")
users = cursor.fetchall()

print("=== USERS TABLE ===")
for u in users:
    print(u)

# Example: Fetch all rooms
cursor.execute("SELECT * FROM rooms")
rooms = cursor.fetchall()

print("\n=== ROOMS TABLE ===")
for r in rooms:
    print(r)

# Example: Fetch all bookings
cursor.execute("SELECT * FROM bookings")
bookings = cursor.fetchall()

print("\n=== BOOKINGS TABLE ===")
for b in bookings:
    print(b)
