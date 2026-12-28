


from validators import validate_course_name, validate_description, validate_id  
from courses import create_course, list_courses, get_course_by_id, search_courses, update_course, set_course_status




def create_course_service():
    course_name = input("Enter course name: ")
    description = input("Enter course description: ")
    
    try:
        validate_course_name(course_name)
        validate_description(description)
    except ValueError as e:
        print(f"Error: {e}")
        return
    existing_course = search_courses(course_name)
    if any(course[1].lower() == course_name.lower() for course in existing_course):
        print("Course with this name already exists.")
        return
    
    create_course(course_name, description)
    print("Course created successfully.")


def list_courses_service():
    courses = list_courses()

    print("List of Courses:")
    print("----------------")
    for course in courses:
        print(f"ID: {course[0]}")
        print(f"Name: {course[1]}")
        print(f"Description: {course[2]}")
        print(f"Created At: {course[4]}")
        print("----------------")
    print()


def get_course_by_id_service():
    try:
        course_id = int(input("Enter course ID: "))
        validate_id(course_id, "Course ID")
    except ValueError as e:
        print(f"Error: {e}")
        return

    course = get_course_by_id(course_id)
    if course:
        print(f"ID: {course[0]}")
        print(f"Name: {course[1]}")
        print(f"Description: {course[2]}")
        print(f"Created At: {course[4]}")
    else:
        print("Course not found.")


def search_courses_service():
    keyword = input("Enter keyword to search courses: ")
    courses = search_courses(keyword)

    if courses:
        print("Search Results:")
        print("----------------")
        for course in courses:
            print(f"ID: {course[0]}")
            print(f"Name: {course[1]}")
            print(f"Description: {course[2]}")
            print(f"Created At: {course[4]}")
            print("----------------")
    else:
        print("No courses found matching the keyword.")


def update_course_service():
    try:
        course_id = int(input("Enter course ID to update: "))
        id_error = validate_id(course_id, "Course ID")
    except ValueError as e:
        print(f"Error: {e}")
        return

    course_name = input("Enter new course name: ")
    description = input("Enter new course description: ")

    try:
        validate_course_name(course_name)
        validate_description(description)
    except ValueError as e:
        print(f"Error: {e}")
        return

    update_course(course_id, course_name, description)
    print("Course updated successfully.")


def set_course_status_service():
    try:
        course_id = int(input("Enter course ID to set status: "))
        id_error = validate_id(course_id, "Course ID")
    except ValueError as e:
        print(f"Error: {e}")
        return

    status_input = input("Enter new status (active/inactive): ").strip().lower()
    if status_input not in ['active', 'inactive']:
        print("Invalid status. Please enter 'active' or 'inactive'.")
        return

    is_active = True if status_input == 'active' else False
    set_course_status(course_id, is_active)
    print(f"Course status updated to {status_input}.")