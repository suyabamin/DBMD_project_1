import mysql.connector as MyConn

mydb=MyConn.connect(host="localhost",user="root",password="Sa205158@#")

print(mydb,"connection established-------")