import mysql.connector

mydb = mysql.connector.connect(

host="localhost",

user="root",

password="serendipity",

database="parking")

mycursor = mydb.cursor()

def add_parking_record():

print("\n- Add Parking Record--")

pid = input("Enter Parking ID: ")

name = input("Enter Parking Name: ")

vehicle_no= input("Enter Vehicle Number: ")

days = int(input("Enter Number of Days for Parking: "))

payment days * 20

sql=

"INSERT INTO parkmaster12 (pid, name, vehicle_no, days, payment) VALUES (%s, %s, %s, %s, %s)"

values = (pid, name, vehicle_no, days, payment)

mycursor.execute(sql, values)

mydb.commit()

print("Record added successfully!")

def view_parking_records():

print("\n-View Parking Records -")

mycursor.execute("SELECT * FROM parkmaster12")

records = mycursor.fetchall()

If records:

print("Parking Records:")

for record in records:

print(record)

else:

print("No records found.")
def delete_parking_record():

print("\n--- Delete Parking Record ---") pid = input("Enter Parking ID to delete: ")

sql = "DELETE FROM parkmaster12 WHERE pid = %s"

mycursor.execute(sql, (pid,))

mydb.commit()

if mycursor.rowcount > 0:

print("Record deleted successfully!")

else:

print("No record found with the given Parking ID.")

def search_parking_record():

print("\n--- Search Parking Record ---") pid = input("Enter Parking ID to search: ")

sql = "SELECT * FROM parkmaster12 WHERE pid = %s"

mycursor.execute(sql, (pid,))

record = mycursor.fetchone()

if record:

print("Record found:", record)

else:

print("No record found with the given Parking ID.")

def update_parking_record():

print("\n--- Update Parking Record ---")

pid = input("Enter Parking ID to update: ")

sql_check = "SELECT * FROM parkmaster12 WHERE pid = %s"

mycursor.execute(sql_check, (pid,))

record = mycursor.fetchone()
If record:

print("Current Record:", record)

name = input("Enter new Parking Name (leave blank to keep unchanged): ") or record[1]

vehicle_no = input("Enter new Vehicle Number (leave blank to keep unchanged): ") or record[2]

days = input("Enter new Number of Days (leave blank to keep unchanged): ")

days = int(days) if days else record [3]

payment = days * 20

sql_update = "UPDATE parkmaster12 SET name = %s, vehicle_no = %s, days = %s, payment = %s WHERE pid = %s"

values = (name, vehicle_no, days, payment, pid)

mycursor.execute(sql_update, values)

mydb.commit()

print("Record updated successfully!")

else:

print("No record found with the given Parking ID.")

def calculate_total_payment():

print("\n- Calculate Total Payment ---")

mycursor.execute("SELECT SUM(payment) FROM parkmaster12")

total_payment = mycursor.fetchone()[0]

if total_payment:

print(f"Total Payment from all records: {total_payment}")

else:

print("No records found to calculate total payment.")

def list_vehicles_by_days():

print("\n--- List Vehicles by Number of Days ---")

days = int(input("Enter the minimum number of days: "))

sql = "SELECT vehicle_no, days FROM parkmaster12 WHERE days >= %s"

mycursor.execute(sql, (days,))

records = mycursor.fetchall()
if records:

print(f"Vehicles parked for {days) or more days:")

for record in records:

print(f"Vehicle No: {record [o]}, Days Parked: {record [1]}")

else:

print(f"No vehicles found parked for {days} or more days.")

def menu():

while True:

print("\n--- Parking Management System ---")

print("1. Add Parking Record")

print("2. View Parking Records")

print("3. Delete Parking Record")

print("4. Search Parking Record")

print("5. Update Parking Record")

print("6. Calculate Total Payment")

print("7. List Vehicles by Number of Days")

print("8. Exit")

choice = input("Enter your choice: ")

if choice == "1":

add_parking_record()

elif choice == "2":

view_parking_records()

elif choice == "3":

delete_parking_record()

elif choice == "4":

search_parking_record()

elif choice == "5":

update_parking_record()

elif choice == "6":
calculate_total_payment()

elif choice == "7":

list_vehicles_by_days()

elif choice == "8":

print("Exiting... Goodbye!")

break

else:

print("Invalid choice. Please try again.")

if name == " main":

menu()
