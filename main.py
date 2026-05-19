import os
import time

# Clear the terminal screen based on the OS
os.system('cls' if os.name == 'nt' else 'clear')

class User:
    def __init__(self, first_name, last_name, email, password, status='inactive'):
        self.first_name = first_name
        self.last_name = last_name
        self.email = email
        self.password = password
        self.status = status

    def display_user(self):
        print(f"First name: {self.first_name}")
        print(f"Last name: {self.last_name}")
        print(f"Email: {self.email}")
        print(f"Status: {self.status}")
        print('_' * 20)


def create_user():
    first_name = input("Enter first name: ")
    last_name = input("Enter last name: ")
    email = input("Enter email: ")
    password = input("Enter password: ")  # Fixed typo "Etner"
    
    return User(first_name, last_name, email, password)


new_users = []

while True:
    print("\nWelcome to user management \n")
    print("\nChoose an action: \n")
    print("1. Add new user")
    print("2. Display all users")
    print("3. Exit \n")
    
    choice = input("Enter your choice: ")
    
    if choice == '1':
        new_users.append(create_user())
        print("User added successfully!")
        time.sleep(2)
        
    elif choice == '2':
        # Added screen clearing using the logic defined at the top of your file
        os.system('cls' if os.name == 'nt' else 'clear') 
        
        if new_users:
            print("Displaying all new users .....")
            time.sleep(1)
            for i in new_users:
                i.display_user()
            time.sleep(2)
        else:
            print("Sorry, didn't find any user to display!")
            time.sleep(2)
            
    elif choice == '3':
        print("Exiting ....")
        break
        
    else:
        print("Invalid choice! Please try again.")
        time.sleep(1.5)
