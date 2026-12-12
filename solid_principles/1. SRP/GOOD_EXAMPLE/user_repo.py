# This file contains an example of good code that follows the SRP for user repository operations
class UserRepository:
    def __init__(self, db, username, password):
        self.db = db
        self.username = username
        self.password = password

    def save_user_to_db(self, user: "User"):
        # Simulating saving user to a database
        print(f"Saving user {user.name} to the database.")
    
    def delete_user_from_db(self, user: "User"):
        # Simulating deleting user from a database
        print(f"Deleting user {user.name} from the database.")

