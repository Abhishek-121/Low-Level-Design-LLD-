# This file contains an example of bad code for Single Responsibility Principle (SRP)
# This class have both user information and database operations, 
# violating SRP (which is a Class must have one reason to change)

class Student:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def get_user_info(self):
        print(f"Name: {self.name}, Age: {self.age}")

    def save_user_to_db(self):
        # Simulating saving user to a database
        print(f"Saving {self.name} to the database")
    
    def delete_user_from_db(self):
        # Simulating deleting user from a database
        print(f"Deleting {self.name} from the database")

