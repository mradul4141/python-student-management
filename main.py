import json
students = []
def save_students():
 with open("student.json","w") as file:
   json.dump(students,file,indent =4)  

def load_students():
   global students

   try:
      with open("student.json","r") as file:
         students = json.load(file)

   except FileNotFoundError:    
      students =[]  

def add_students():
     
    name = input("Enter the name of student :")
    roll_no= int(input("Enter the roll_no of student :"))
    age = int(input("Enter the age of student :"))
    course = input("Enter the course of student :")  

    student = {
    "name": name,
    "roll_no": roll_no,
    "age": age,
    "course": course,
    }   
    for existing_student in students:
     if existing_student["roll_no"] == roll_no:
        print("Roll number already exists!")
        return
    students.append(student)
    save_students()
    

    print("\n*********Student Details*********")
    print("Name :",name)
    print("Roll_no :",roll_no)
    print("age :",age)
    print("course :",course)
    print("________Details Added successfully______________")

############# TO View The Students ################

def view_students():
    if len(students) == 0:
        print("Student Record not found ")
    else :
       print("\n******* ALL Students *************")

       for student in students:
        print("Name :",student["name"])
        print("Roll_no:",student["roll_no"])
        print("Age :",student["age"])
        print("Course :",student["course"])

########### To search the student ###################

def search_students():
   roll = int(input("Enter the ROLL_NO of student:"))
 
   for student in students:
      if student["roll_no"]== roll:
         print("__Student Found__") 
         print("Name :",student["name"])
         print("roll_no :",student["roll_no"])
         print("age :",student["age"])
         print("course :",student["course"])
         return
   print(" Student not Found")

########### DELETE STUDENT ###################

def delete_student():
   roll = int(input("Enter Roll_no :"))
   for student in students:
      if student["roll_no"] ==roll:
        students.remove(student)
        save_students()
        print("INFO DELETED")
        return
   print("Student not found")  

############ UPDATE DETAILS ###############

def update_students():
   roll =int(input("Enter your roll_no"))
    
   for student in students:
      if student["roll_no"] ==roll:
         print("Student Found")
         new_course = input(f"Enter new course ({student['course']}): ") 
         new_roll_no = int( input(f"Enter new roll_no ({student['roll_no']}): "))   
         new_age = int(input(f"Enter new age ({student['age']}): "))   
         new_name = input(f"Enter new name ({student['name']}): ")
         for existing_student in students:
             if (existing_student["roll_no"] == new_roll_no
                     and existing_student is not student):
                 print("Roll number already exists!")
                 return
         student["course"] = new_course
         student["roll_no"] = new_roll_no
         student["age"] = new_age
         student["name"] = new_name 
         save_students()
         print("student Updated")
         return
   print("Student NOt found")     

####### MENU CODE ####################
if __name__=="__main__":
 load_students()
 print("What you need to know ")
 print("Press 1 to ADD Student")
 print("Press 2 to View Added Students.")
 print("Press 3 to Search the student")
 print("Press 4 to delete the student")
 print("Press 5 to update student.")
 print("Press 6 to Exit the Program.")

 while True:
   try:
     choice = int(input("Enter your choice: "))
   except ValueError:
     print("Please enter a valid number!")
     continue
   if choice == 1:
      print("----ADD DETAILS----")
      add_students()
   
   elif choice == 2:
     print("---ADDED STUDENTS---")
     view_students()
   
   elif choice == 3:
     print("----SEARCH STUDENT----")
     search_students()
   elif choice ==4:
     print("----DELETE STUDENT----")
     delete_student()
   elif choice ==5:
     print("----UPDATE DETAILS----")
     update_students()
   elif choice ==6:
     print("Thanks")
     break
   else:  
     print("Invalid choice")


