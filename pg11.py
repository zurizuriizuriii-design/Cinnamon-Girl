# relationship between classes
class Teacher: 
    def __init__(self, name): 
        self.name = name 
        self.courses = [] 

    def assign_course(self, course): 
        self.courses.append(course) 
        course.teacher = self 

    def __str__(self): 
        return self.name 

class Student: 
    def __init__(self, name): 
        self.name = name 
        self.courses = [] 

    def enroll(self, course): 
        if course not in self.courses: 
            self.courses.append(course) 
            course.students.append(self) 

    def __str__(self): 
        return self.name 

class Course: 
    def __init__(self, title): 
        self.title = title 
        self.teacher = None 
        self.students = [] 

    def __str__(self): 
        return self.title 

t1 = Teacher("Mr.Kumar") 
t2 = Teacher("Ms.Priya") 
s1 = Student("Arun") 
s2 = Student("Divya") 
s3 = Student("Rahul") 
c1 = Course("Python") 
c2 = Course("Data science") 
c3 = Course("AI") 

t1.assign_course(c1) 
t1.assign_course(c2) 
t2.assign_course(c3) 

s1.enroll(c1) 
s1.enroll(c2) 
s2.enroll(c1) 
s2.enroll(c3) 

print("---Teachers and their courses (One-to-Many)---") 
for teacher in [t1, t2]: 
    print(f"{teacher.name} teaches:") 
    for course in teacher.courses: 
        print(" -", course.title) 

print("\n---Courses and students (Many-to-Many)---") 
for course in [c1, c2, c3]: 
    print(f"{course.title} students:") 
    for student in course.students: 
        print(" -", student.name)