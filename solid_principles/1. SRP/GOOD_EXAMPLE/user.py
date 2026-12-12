# This file contains an example of good code that follows the Single Responsibility Principle (SRP)
class User:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def get_user_info(self):
        print(f"Name: {self.name}, Age: {self.age}")

    def is_adult(self)-> bool:
        return self.age > 18 

