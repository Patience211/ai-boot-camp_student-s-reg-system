#Student Registration System

#we use a list to store student's dictionaries
#Each dictionary represents a student's records
students_db = []
def add_student():
    print("\n---Register New Student ---")
    student_id = input("Enter Student's id")
    student_name = input("Enter Student's name")
    student_gender = input("Enter student's gender")
    student_class = input("Enter student's class")

    #create a dictionary for a new student
    new_student = {
        "id": student_id,
        "name": student_name,
        "gender": student_gender,
        "class": student_class,
    }
    #Add the dictionary to the main list
    students_db.append(new_student)
    print(f"success: {student_name} has been registered")
def remove_student():
    print("\n---Update student info---") 
    target_id = input ("Enter the id of the student to update") 

    #Search for the student using id
    for student in students_db:
        if student["id"] == target_id:
            students_db.remove(student)
            print(f"success: student id {target_id}removed.")
            return #Exit the function if found and removed
    print("Error: Student id not found") 

def update_student():
    print("\n--- Update student info---")
    target_id = input("Enter the id of the student to update: ")

     for student in students_db
    if student["id"] == target_id:
        print(f"current info {student}")
        student["student_name"]=input["Enter new name(or press enter to maintain current:)":]
        student["student_gender"]=input["Enter new gender(or press enter to maintain current)":]
        student["student_class"]=input["Enter new class(0r press enter to maintain current one)":]
        print("Update complete!")
        return
    
    print("Error student id found.")
def display_students():
    print("\n--- Current Student List---")   
    if not students_db:
        print("The school registryis currently empty.")
    else:
        #Loop through the list and print formatted details
        for student in students_db:
            print(f"id: {student['id']} | Name: {student['student_name']} | Gender: {student['student_gender']} | Class: {student['student_class']}")    

def main_menu():
    """ This funstion acts as the control center for the system."""
    while True:
        print("\n=== School Registration System ===")
        print("1. Add new student")
        print("2. Remove student")
        print("3. Update student informaiont")
        print("4. Show student list")
        print("5. Exit")
         
        choice = input("Select an option (1-5): ")
        if choice == '1':
            add_student()
        elif choice == '2':
            remove_student() 
        elif choice == '3':
            update_student()
        elif choice =='4':
            display_students() 
        elif choice == '5':
            print (" successfully accomplished.") 
        else:
            print("not recognised. Please try again")
#Start the program
if _student_name_ == "_main_" :
    main_menu()           
            
            







        



        


        
            




