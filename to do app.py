import json
import os

USERS_FILE = "users.json"

# ----------------------------
# Helper functions for storage
# ----------------------------

def load_users():
    if not os.path.exists(USERS_FILE):
        return {}
    with open(USERS_FILE, "r") as file:
        return json.load(file)

def save_users(users):
    with open(USERS_FILE, "w") as file:
        json.dump(users, file, indent=4)


# ----------------------------
# Registration & Login
# ----------------------------

def register():
    users = load_users()
    print("\n--- REGISTER ---")
    username = input("Enter a username: ")

    if username in users:
        print("❌ Username already exists. Please try logging in.")
        return None

    password = input("Enter a password: ")
    users[username] = {"password": password, "tasks": []}
    save_users(users)

    print("✅ Registration successful!")
    return username


def login():
    users = load_users()
    print("\n--- LOGIN ---")
    username = input("Enter your username: ")

    if username not in users:
        print("❌ User not found. Please register first.")
        return None

    password = input("Enter your password: ")

    if users[username]["password"] != password:
        print("❌ Incorrect password.")
        return None

    print("✅ Login successful!")
    return username


# ----------------------------
# To-Do List Features
# ----------------------------

def show_menu():
    print("\n--- TO-DO MENU ---")
    print("1. View tasks")
    print("2. Add a task")
    print("3. Delete a task")
    print("4. Logout")

def todo_app(username):
    users = load_users()

    while True:
        show_menu()
        choice = input("Choose an option: ")

        if choice == "1":
            print("\nYour tasks:")
            tasks = users[username]["tasks"]
            if not tasks:
                print("🟡 No tasks yet.")
            else:
                for i, task in enumerate(tasks, 1):
                    print(f"{i}. {task}")

        elif choice == "2":
            task = input("Enter a new task: ")
            users[username]["tasks"].append(task)
            save_users(users)
            print("✅ Task added!")

        elif choice == "3":
            tasks = users[username]["tasks"]
            if not tasks:
                print("🟡 No tasks to delete.")
                continue

            for i, task in enumerate(tasks, 1):
                print(f"{i}. {task}")

            try:
                delete_index = int(input("Enter task number to delete: ")) - 1
                removed_task = tasks.pop(delete_index)
                save_users(users)
                print(f"🗑 Deleted: {removed_task}")
            except:
                print("❌ Invalid choice.")

        elif choice == "4":
            print("🔒 Logged out.")
            break

        else:
            print("❌ Invalid option.")


# ----------------------------
# Main Program Loop
# ----------------------------

def main():
    while True:
        print("\n=== TO-DO LIST APP ===")
        print("1. Login")
        print("2. Register")
        print("3. Exit")

        choice = input("Choose an option: ")

        if choice == "1":
            user = login()
            if user:
                todo_app(user)

        elif choice == "2":
            user = register()
            if user:
                todo_app(user)

        elif choice == "3":
            print("👋 Goodbye!")
            break

        else:
            print("❌ Invalid option.")

# Start the app
main()
