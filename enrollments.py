

from database import get_connection, close_connection


def enroll_user(user_id, course_id):
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("INSERT INTO enrollments (user_id, course_id) VALUES (%s, %s)", (user_id, course_id))
    conn.commit()
    close_connection(conn, cur) 



def cancel_enrollment(user_id, course_id):
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("UPDATE enrollments SET status = 'cancelled' WHERE user_id = %s AND course_id = %s AND status = 'active'", (user_id, course_id))
    conn.commit()
    close_connection(conn, cur)

def complete_enrollment(user_id, course_id):
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("UPDATE enrollments SET status = 'completed' WHERE user_id = %s AND course_id = %s AND status = 'active'", (user_id, course_id))
    conn.commit()
    close_connection(conn, cur)

def get_user_courses(user_id):
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("SELECT u.name,c.course_name,c.description FROM courses c JOIN enrollments e ON c.course_id = e.course_id JOIN users u ON e.user_id = u.user_id WHERE e.user_id = %s", (user_id,))
    courses = cur.fetchall()
    close_connection(conn, cur)
    return courses

def get_course_users(course_id):
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("SELECT u.user_id, u.name, u.email,c.course_name FROM users u JOIN enrollments e ON u.user_id = e.user_id JOIN courses c ON e.course_id = c.course_id WHERE e.course_id = %s", (course_id,))
    users = cur.fetchall()
    close_connection(conn, cur)
    return users

def get_enrollment_summary():
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("SELECT COUNT(*) as total_enrollments FROM enrollments")
    summary = cur.fetchone()
    close_connection(conn, cur)
    return summary

def get_user_enrollment_history(user_id):
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("SELECT e.*, c.course_name FROM enrollments e JOIN courses c ON e.course_id = c.course_id WHERE e.user_id = %s", (user_id,))
    history = cur.fetchall()
    close_connection(conn, cur)
    return history

