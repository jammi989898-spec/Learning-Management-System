



from services.user_service import create_user_new, list_users_service, get_user_by_id_service, find_user_by_email_service, update_user_service, delete_user_service
from services.course_service import create_course_service,list_courses_service, get_course_by_id_service,search_courses_service, update_course_service,set_course_status_service   
from services.enrollment_service import enroll_user_service, cancel_enrollment_service,complete_enrollment_service, get_user_courses_service, get_course_users_service, get_enrollment_summary_service, get_user_enrollment_history_service

def show_menu():
    print("Learning Management System Menu:")
    print("--------------------------------")
    print("Student Management System Menu:")
    print("1. Create User")
    print("2. Get User by ID")
    print("3. List Users")
    print("4. Get User by Email")
    print("5. Update User")
    print("6. Delete User")

    print()
    print("Course Management System Menu:")
    print("7. Create Course")
    print("8. List Courses")
    print("9. Get Course by ID")
    print("10. Search Courses")
    print("11. Update Course")
    print("12. Set Course Status")

    print()
    print("Enrollment Management System Menu:")
    print("13. Enroll User in Course")
    print("14. Cancel Enrollment")
    print("15. Complete Enrollment")
    print("16. Get User Courses")
    print("17. Get Course Users")
    print("18. Get Enrollment Summary")
    print("19. Get User Enrollment History")
    print("20. Exit")



while True:
    show_menu()
    choice = input("Enter your choice (1-20): ")
    if choice == "1":
        create_user_new()

    elif choice == "2":
        get_user_by_id_service()    

    elif choice == "3":
        list_users_service()

    elif choice == "4":
        find_user_by_email_service()    

    elif choice == "5":
        update_user_service()

    elif choice == "6":
        delete_user_service()

    elif choice == "7":
        create_course_service()

    elif choice == "8":
        list_courses_service()

    elif choice == "9":
        get_course_by_id_service()

    elif choice == "10":
        search_courses_service()

    elif choice == "11":
        update_course_service()

    elif choice == "12":
        set_course_status_service() 

    elif choice == "13":
        enroll_user_service()
    elif choice == "14":    
        cancel_enrollment_service() 

    elif choice == "15":
        complete_enrollment_service()   

    elif choice == "16":
        get_user_courses_service()

    elif choice == "17":
        get_course_users_service()

    elif choice == "18":
        get_enrollment_summary_service()

    elif choice == "19":
        get_user_enrollment_history_service()

    elif choice == "20":
        print("Exiting the program.")
        break