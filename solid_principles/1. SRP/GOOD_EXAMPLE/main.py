# This file demonstrates the usage of the User and UserRepository classes following the SRP
from user import User
from user_repo import UserRepository

user_info = User("Abhi", 28)
user_db = UserRepository("UserDb", "admin", "pwd123")

user_info.get_user_info()
user_db.save_user_to_db(user_info)

