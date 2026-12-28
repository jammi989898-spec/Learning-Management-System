

from users import create_user, get_user_by_id,list_users, get_user_by_email, update_user, delete_user 

def test_create_user():
    create_user("Jamil Doe", "khalid.doe@example.com")
    pass


##def test_list_users():
   
def test_duplicate_email_rejected():
    create_user("Jane Doe", "khalid.doe@example.com")
    pass



def test_update_user():
    update_user(1, "Jane Doe", "jane.doe@example.com")
    pass

##test_update_user()

def test_delete_user():
    delete_user(1)
    pass

##test_delete_user()

def list_of_users():
    users = list_users()
    print(users)
    pass

##list_of_users()

def test_find_user_by_email():
    user = get_user_by_email("khalid.doe@example.com")
    print(user)

##test_find_user_by_email()

def test_find_user_by_id():
    user = get_user_by_id(7)
    print(user)

test_find_user_by_id()