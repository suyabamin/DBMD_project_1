import mysql.connector as MyConn 

mydb=MyConn.connect(host="localhost",user="root",password="Sa205158@#")

db_cursor=mydb.cursor()
db_cursor.execute("create database Hotel_booking_mt1")

print("database created !!!")