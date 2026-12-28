import pickle
print("====STUDENT MANAGEMENT SYSTEM====")
try:
    Student_file=open("Student.dat","rb")
    Student=pickle.load(Student_file)
    Student_file.close()
except  (FileNotFoundError,EOFError):
    Student=[]
while True:
    print("1:Add Student details")
    print("2:View Students details")
    print("3:Search Student")
    print("4:Update Student")
    print("5:Delete Student")
    print("6:Exit")
    choice=int(input("Enter your choice 1,2,3,4,5,6: "))

    #ADDING DETAILS OF STUDENTS
    if choice==1:
        Name=input("Enter the name of the Student: ")
        Roll_no=int(input("Enter the roll no of the Student: "))
        Age=int(input("Enter the age of the Student: "))
        Course=input("Enter the course of the student: ")
        Marks=int(input("Enter the marks of the Student: "))
        student_details={"Name":Name,"Roll_no":Roll_no,"Age":Age,"Course":Course,"Marks":Marks}
        Student.append(student_details)
        file=open("Student.dat","wb")
        pickle.dump(Student,file)
        file.close()

    #FOR PRINTING THE DETAILS OF STUDENTS
    elif choice==2:
        if Student==[]:
            print("No Student Details Found")
        else:
            for s_details in Student:
                print(s_details)

    #FOR SERACHING OF A STUDENT
    elif choice==3:
        search_roll=int(input("enter the Roll no of the student: "))
        for s_details in Student:
            if search_roll==s_details["Roll_no"]:
                print("Student Found")
                break
        else:
            print("Student Not Found")

    #FOR UPDATING STUDENT'S DETAILS
    elif choice==4:
        search_roll=int(input("Enter the roll no of the student: "))
        new_marks=int(input("Enter the new marks of the Student: "))
        for s_details in Student:
            if search_roll==s_details["Roll_no"]:
                s_details["Marks"]=new_marks
                file=open("Student.dat","wb")
                pickle.dump(Student,file)
                file.close()
                print("Update Successfully")
                print(Student)
                break
        else:
            print("Not Updated Successfully Student not Found")
           

    #FOR DELETING THE STUDENT'S DETAILS
    elif choice==5:
        search_roll=int(input("Enter the roll no of the Student: "))
        for s_details in Student:
            if search_roll==s_details["Roll_no"]:
                Student.remove(s_details)
                file=open("Student.dat","wb")
                pickle.dump(Student,file)
                file.close()
                print("Student Details Removed Successfully")
                print(Student)
                break
        else:
            print("Not Deleted Student not Found")
                
    #FOR EXITING OF THE LOOP
    elif choice==6:
        print("thanks for entering the details.Exit!")
        break
    else:   
        print("Invalid Choice")
        continue

        
        
    
