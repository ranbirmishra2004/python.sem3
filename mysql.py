"""
Q16: MySQL Student Database with CRUD Operations
Requires: pip install mysql-connector-python
"""

import mysql.connector
from mysql.connector import Error

class StudentDatabase:
    def __init__(self, host="localhost", user="root", password="", database="school_db"):
        self.host = host
        self.user = user
        self.password = password
        self.database = database
        self.connection = None
        
    def connect(self):
        """Establish database connection"""
        try:
            self.connection = mysql.connector.connect(
                host=self.host,
                user=self.user,
                password=self.password
            )
            if self.connection.is_connected():
                print("Successfully connected to MySQL")
                self.create_database()
                return True
        except Error as e:
            print(f"Error connecting to MySQL: {e}")
            return False
    
    def create_database(self):
        """Create database if not exists"""
        try:
            cursor = self.connection.cursor()
            cursor.execute(f"CREATE DATABASE IF NOT EXISTS {self.database}")
            cursor.execute(f"USE {self.database}")
            print(f"Database '{self.database}' is ready")
            cursor.close()
        except Error as e:
            print(f"Error creating database: {e}")
    
    def create_table(self):
        """Create students table"""
        try:
            cursor = self.connection.cursor()
            create_table_query = """
            CREATE TABLE IF NOT EXISTS students (
                roll_no INT PRIMARY KEY,
                name VARCHAR(100) NOT NULL,
                marks FLOAT NOT NULL,
                grade VARCHAR(2)
            )
            """
            cursor.execute(create_table_query)
            print("Table 'students' created successfully")
            cursor.close()
        except Error as e:
            print(f"Error creating table: {e}")
    
    def insert_initial_records(self):
        """Insert multiple initial records"""
        try:
            cursor = self.connection.cursor()
            students = [
                (101, "Alice Smith", 85.5, "A"),
                (102, "Bob Johnson", 78.0, "B"),
                (103, "Charlie Brown", 92.5, "A"),
                (104, "Diana Prince", 88.0, "A"),
                (105, "Eve Wilson", 75.5, "B")
            ]
            
            insert_query = """
            INSERT INTO students (roll_no, name, marks, grade) 
            VALUES (%s, %s, %s, %s)
            """
            
            cursor.executemany(insert_query, students)
            self.connection.commit()
            print(f"{cursor.rowcount} records inserted successfully")
            cursor.close()
        except Error as e:
            print(f"Error inserting records: {e}")
    
    def display_all_students(self):
        """Display all student records"""
        try:
            cursor = self.connection.cursor()
            cursor.execute("SELECT * FROM students ORDER BY roll_no")
            records = cursor.fetchall()
            
            if records:
                print("\n" + "="*70)
                print(f"{'Roll No':<10} {'Name':<25} {'Marks':<10} {'Grade':<5}")
                print("="*70)
                for row in records:
                    print(f"{row[0]:<10} {row[1]:<25} {row[2]:<10.2f} {row[3]:<5}")
                print("="*70 + "\n")
            else:
                print("No records found in the database.\n")
            
            cursor.close()
        except Error as e:
            print(f"Error displaying records: {e}")
    
    def add_student(self):
        """Add a new student record"""
        try:
            print("\n--- Add New Student ---")
            roll_no = int(input("Enter Roll Number: "))
            name = input("Enter Name: ")
            marks = float(input("Enter Marks: "))
            grade = input("Enter Grade: ")
            
            cursor = self.connection.cursor()
            insert_query = """
            INSERT INTO students (roll_no, name, marks, grade) 
            VALUES (%s, %s, %s, %s)
            """
            cursor.execute(insert_query, (roll_no, name, marks, grade))
            self.connection.commit()
            print(f"Student {name} added successfully!\n")
            cursor.close()
        except mysql.connector.IntegrityError:
            print(f"Error: Roll number {roll_no} already exists!\n")
        except ValueError:
            print("Error: Invalid input format!\n")
        except Error as e:
            print(f"Error adding student: {e}\n")
    
    def update_marks(self):
        """Update marks for a student"""
        try:
            print("\n--- Update Student Marks ---")
            roll_no = int(input("Enter Roll Number: "))
            new_marks = float(input("Enter New Marks: "))
            
            cursor = self.connection.cursor()
            update_query = "UPDATE students SET marks = %s WHERE roll_no = %s"
            cursor.execute(update_query, (new_marks, roll_no))
            self.connection.commit()
            
            if cursor.rowcount > 0:
                print(f"Marks updated successfully for roll number {roll_no}!\n")
            else:
                print(f"No student found with roll number {roll_no}.\n")
            
            cursor.close()
        except ValueError:
            print("Error: Invalid input format!\n")
        except Error as e:
            print(f"Error updating marks: {e}\n")
    
    def delete_student(self):
        """Delete a student record"""
        try:
            print("\n--- Delete Student ---")
            roll_no = int(input("Enter Roll Number to delete: "))
            
            confirm = input(f"Are you sure you want to delete roll number {roll_no}? (yes/no): ")
            if confirm.lower() not in ['yes', 'y']:
                print("Deletion cancelled.\n")
                return
            
            cursor = self.connection.cursor()
            delete_query = "DELETE FROM students WHERE roll_no = %s"
            cursor.execute(delete_query, (roll_no,))
            self.connection.commit()
            
            if cursor.rowcount > 0:
                print(f"Student with roll number {roll_no} deleted successfully!\n")
            else:
                print(f"No student found with roll number {roll_no}.\n")
            
            cursor.close()
        except ValueError:
            print("Error: Invalid input format!\n")
        except Error as e:
            print(f"Error deleting student: {e}\n")
    
    def search_by_roll_no(self):
        """Search student by roll number"""
        try:
            print("\n--- Search Student ---")
            roll_no = int(input("Enter Roll Number to search: "))
            
            cursor = self.connection.cursor()
            search_query = "SELECT * FROM students WHERE roll_no = %s"
            cursor.execute(search_query, (roll_no,))
            record = cursor.fetchone()
            
            if record:
                print("\n" + "="*70)
                print(f"{'Roll No':<10} {'Name':<25} {'Marks':<10} {'Grade':<5}")
                print("="*70)
                print(f"{record[0]:<10} {record[1]:<25} {record[2]:<10.2f} {record[3]:<5}")
                print("="*70 + "\n")
            else:
                print(f"No student found with roll number {roll_no}.\n")
            
            cursor.close()
        except ValueError:
            print("Error: Invalid input format!\n")
        except Error as e:
            print(f"Error searching student: {e}\n")
    
    def close_connection(self):
        """Close database connection"""
        if self.connection and self.connection.is_connected():
            self.connection.close()
            print("MySQL connection closed")


def main():
    # Database configuration - Update these as per your setup
    db = StudentDatabase(
        host="localhost",
        user="root",
        password="your_password",  # Change this
        database="school_db"
    )
    
    if not db.connect():
        return
    
    db.create_table()
    
    # Insert initial records (comment out after first run if needed)
    print("\nInserting initial records...")
    db.insert_initial_records()
    
    while True:
        print("\n" + "="*50)
        print("STUDENT DATABASE MANAGEMENT SYSTEM")
        print("="*50)
        print("1. Display All Students")
        print("2. Add New Student")
        print("3. Update Student Marks")
        print("4. Delete Student")
        print("5. Search Student by Roll Number")
        print("6. Exit")
        print("="*50)
        
        try:
            choice = int(input("Enter your choice (1-6): "))
            
            if choice == 1:
                db.display_all_students()
            elif choice == 2:
                db.add_student()
            elif choice == 3:
                db.update_marks()
            elif choice == 4:
                db.delete_student()
            elif choice == 5:
                db.search_by_roll_no()
            elif choice == 6:
                print("\nExiting program...")
                break
            else:
                print("Invalid choice! Please enter a number between 1 and 6.\n")
        
        except ValueError:
            print("Invalid input! Please enter a number.\n")
        except KeyboardInterrupt:
            print("\n\nProgram interrupted by user.")
            break
    
    db.close_connection()


if __name__ == "__main__":
    main()