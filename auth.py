import json

class AuthService:
    def __init__(self, filename="users.txt"):
        self.filename = filename
        self.users = self.load_users()

    def load_users(self):
        try:
            with open(self.filename, "r") as file:
                return json.load(file)
        except:
            return {}

    def save_users(self):
        with open(self.filename, "w") as file:
            json.dump(self.users, file, indent=4)

    def login(self, username, password):
        if username not in self.users:
            raise ValueError("User not found")

        user = self.users[username]

        if user["password"] != password:
            raise ValueError("Incorrect password")

        print("Login Successful!")

        if user.get("first_login", False):
            print("⚠ Default password detected. Please change your password.")
            return {"username": username, **user, "force_change": True}

        return {"username": username, **user}

    def change_password(self, username, new_password):
        if not new_password:
            raise ValueError("Password cannot be empty")

        self.users[username]["password"] = new_password
        self.users[username]["first_login"] = False
        self.save_users()
        print("Password updated successfully")

    #USERNAME = STUDENT ID
    def create_user_for_student(self, student_id, name):
        username = str(student_id)   

        if username not in self.users:
            self.users[username] = {
                "password": "1234",
                "role": "user",
                "student_id": student_id,
                "first_login": True,
                "name": name
            }
        self.save_users()

        print(f"User account created for {name} (ID: {student_id})")

    def delete_user(self, student_id):
        username = str(student_id)

        if username in self.users:
            del self.users[username]
            self.save_users()
            print(f"User account for ID {student_id} deleted")