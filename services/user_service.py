





from validators import validate_email, validate_email, validate_name, validate_id 

from users import create_user, get_user_by_id, list_users, get_user_by_email, update_user, delete_user  


def create_user_new():
    
    
    name = input("Enter user name: ")
    email = input("Enter user email: ")
    try:
        validate_name(name)
        validate_email(email)
    except Exception as e:
        print(f"Error: {e}")
        return 
    
    now_check_duplicate = get_user_by_email(email)
   
    if now_check_duplicate:
        print("User with this email already exists.")
        return

    create_user(name, email)
    print("User created successfully.")
    







def list_users_service():
    users = list_users()

    print("List of Users:")
    print("----------------")
    for user in users:
        print(f"ID: {user[0]}")
        print(f"Name: {user[1]}")
        print(f"Email: {user[2]}")    
        print(f"Created At: {user[3]}")
        print("----------------")
    print()




def get_user_by_id_service():
   
    try:
        user_id = int(input("Enter user ID: "))
        validate_id(user_id, "User ID")

       
    except ValueError as e:
        print(f"Error: {e}")
        return

  


    user = get_user_by_id(user_id)
    if user:
        print("User Details:")
        print("----------------")
        print(f"ID: {user[0]}")
        print(f"Name: {user[1]}")
        print(f"Email: {user[2]}")
        print(f"Created At: {user[3]}")
        print("----------------")
    else:
        print("User not found.")

def find_user_by_email_service():
    email = input("Enter user email: ")

    try:
        email_error = validate_email(email) 
        
    except Exception as e:
        print(f"Error: {e}")
        return
    
    user = get_user_by_email(email)
    if user:
        print("User Details:")
        print("----------------")
        print(f"ID: {user[0]}")
        print(f"Name: {user[1]}")
        print(f"Email: {user[2]}")
        print(f"Created At: {user[3]}")
        print("----------------")
    else:
        print("User not found.")

def update_user_service():
    try:
        user_id = int(input("Enter user ID to update: "))
        id_error = validate_id(user_id, "User ID")
    except ValueError:
        print("Invalid user ID. Please enter a valid integer.")
        return
   
    if not get_user_by_id(user_id):
        print("User not found.")
        return  
    

    name = input("Enter new user name: ")
    email = input("Enter new user email: ")
    try:
        validate_name(name)
        validate_email(email)
    except Exception as e:
        print(f"Error: {e}")
        return

    existing_user_email = get_user_by_email(email)
   
    if existing_user_email:
        if existing_user_email[0] != user_id:
            print("Another user with this email already exists.")
            return
   
    update_user(user_id, name, email)
    print("User updated successfully.")
    print()

def delete_user_service():

    try:
        user_id = int(input("Enter user ID to delete: "))
        validate_id(user_id, "User ID")
    except ValueError as e:
        print(f"Error: {e}")
        return
    
   

    if not get_user_by_id(user_id):
        print("User not found.")
        return

    delete_user(user_id)
    print("User deleted successfully.")
    print()