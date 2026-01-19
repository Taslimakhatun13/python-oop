class Course:
    def __init__(self,course_name):
      self.course_name=course_name
class Student:
    def __init__(self,name,roll,course,password):
      self.name =name
      self.roll = roll
      self.course =course
      self.__password =password

    def get_password(self):
          return self.__password
    def save_to_file(self):
      with open("student,txt","a") as file: file.write(f"{self.name},{self.roll},{self.course.course_name}\n")

def show_all_students():
    try:
        with open("student,txt", "r") as file:
            print("\n-- All Student--")
            for line in file:
               name,roll,course=line.strip().split(",")
            print(f"Name:{name},Roll:{roll},Course:{course},")
    except FileNotFoundError:
        print("No Student data found")
course1=Course("python")
student1=Student("rahim",12,course1,"rahim12")
student1.save_to_file()

show_all_students()
print("\npassword access using getter:",student1.get_password())

