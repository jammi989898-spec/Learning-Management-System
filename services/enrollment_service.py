

from users import get_user_by_id
from courses import get_course_by_id

from validators import validate_id
from enrollments import enroll_user, cancel_enrollment, complete_enrollment, get_user_courses, get_course_users, get_enrollment_summary, get_user_enrollment_history



def enroll_user_service():
    try:
        user_id = int(input("Enter user ID: "))
        course_id = int(input("Enter course ID: "))
        validate_id(user_id, "User ID")
        validate_id(course_id, "Course ID")
    except ValueError as e:
        print(f"Error: {e}")
        return

    try:
        enroll_user(user_id, course_id)
        print("User enrolled in the course successfully.")
    except Exception as e:
        print(f"Error: {e}")
        return

    
def cancel_enrollment_service():
    try:
        user_id = int(input("Enter user ID: "))
        course_id = int(input("Enter course ID: "))
        validate_id(user_id, "User ID")
        validate_id(course_id, "Course ID")
    except ValueError as e:
        print(f"Error: {e}")
        return
    existing_user = get_user_by_id(user_id)
    if not existing_user:
        print("User not found.")
        return
    
    existing_course = get_course_by_id(course_id)
    if not existing_course:
        print("Course not found.")
        return

    try:
        cancel_enrollment(user_id, course_id)
        print("Enrollment canceled successfully.")  
        
    except Exception as e:
        print(f"Error: {e}")
        return
    

def complete_enrollment_service():
    try:
        user_id = int(input("Enter user ID: "))
        course_id = int(input("Enter course ID: "))
        validate_id(user_id, "User ID")
        validate_id(course_id, "Course ID")
    except ValueError as e:
        print(f"Error: {e}")
        return
    
    existing_user = get_user_by_id(user_id)
    if not existing_user:
        print("User not found.")
        return

    existing_course = get_course_by_id(course_id)
    if not existing_course:
        print("Course not found.")
        return
    
    
    try:
        complete_enrollment(user_id, course_id)
        print("Enrollment completed successfully.")
    except Exception as e:
        print(f"Error: {e}")
        return

def get_user_courses_service():
    try:
        user_id = int(input("Enter user ID: "))
        validate_id(user_id, "User ID")
    except ValueError as e:
        print(f"Error: {e}")
        return

    courses = get_user_courses(user_id)
    if courses:
        for course in courses:
            print("User Courses:")
            print("----------------")
           
            print(f"Name: {course[0]}")
            print(f"Course Name: {course[1]}")
            print(f"Description: {course[2]}")
            
            print("----------------")
    
    else:
        print("No courses found for the user.")

def get_course_users_service():
    try:
        course_id = int(input("Enter course ID: "))
        validate_id(course_id, "Course ID")
    except ValueError as e:
        print(f"Error: {e}")
        return

    users = get_course_users(course_id)
    if users:
        print("Course Users:")
        print("----------------")
        for user in users:
            print(f"User ID: {user[0]}")
            print(f"Name: {user[1]}")
            print(f"Email: {user[2]}")
            print(f"Course Name: {user[3]}")
            print("----------------")
    else:
        print("No users found for the course.")

def get_enrollment_summary_service():


    summary = get_enrollment_summary()
    if summary:
        print("Enrollment Summary:")
        print("----------------")
        print(f"Total Enrollments: {summary[0]}")
           
        print("----------------")
    else:
        print("No enrollment data found for the user.")

def get_user_enrollment_history_service():
    try:
        user_id = int(input("Enter user ID: "))
        validate_id(user_id, "User ID")
    except ValueError as e:
        print(f"Error: {e}")
        return

    history = get_user_enrollment_history(user_id)
    if history:
        print("Enrollment History:")
        print("----------------")
        for record in history:
          print(f"Enrollment ID: {record[0]}")
          print(f"User ID: {record[1]}")
          print(f"Course ID: {record[2]}")
          print(f"Enrollment Date: {record[3]}")
          print(f"Status: {record[4]}")
          print(f"Course Name: {record[5]}")
          print("----------------")
    else:
        print("No enrollment history found for the user.")