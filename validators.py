






def validate_name(name):
    if not isinstance(name, str) or not name.strip():
        raise ValueError("Name must be a non-empty string.")        

def validate_email(email):
    if  not isinstance(email, str) or not email.strip():
        raise ValueError("Email must be a non-empty string.")    

def validate_course_name(course_name):
    if not isinstance(course_name, str) or not course_name.strip():
        raise ValueError("Course name must be a non-empty string.")    

def validate_description(description):
    if not isinstance(description, str) or not description.strip():
        raise ValueError("Description must be a non-empty string.")    

def validate_id(value, field_name="id"):
    if not isinstance(value, int) or value <= 0:
        raise ValueError(f"{field_name} must be a positive integer.")