

from database import get_connection, close_connection   

def create_course(course_name, description):
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("INSERT INTO courses (course_name, description) VALUES (%s, %s)", (course_name, description))
    conn.commit()
    close_connection(conn, cur)

def list_courses(active_only=True):
    conn = get_connection()
    cur = conn.cursor()
    if active_only:
        cur.execute("SELECT * FROM courses WHERE is_active = TRUE")
    else:
        cur.execute("SELECT * FROM courses")
    courses = cur.fetchall()
    close_connection(conn, cur)
    return courses

def get_course_by_id(course_id):
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("SELECT * FROM courses WHERE course_id = %s", (course_id,))
    course = cur.fetchone()
    close_connection(conn, cur)
    return course

def search_courses(keyword):
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("SELECT * FROM courses WHERE course_name LIKE %s OR description LIKE %s", (f"%{keyword}%", f"%{keyword}%"))
    courses = cur.fetchall()
    close_connection(conn, cur)
    return courses

def update_course(course_id, course_name, description):
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("UPDATE courses SET course_name = %s, description = %s WHERE course_id = %s", (course_name, description, course_id))
    conn.commit()
    close_connection(conn, cur)

def set_course_status(course_id, is_active):
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("UPDATE courses SET is_active = %s WHERE course_id = %s", (is_active, course_id))
    conn.commit()
    close_connection(conn, cur)