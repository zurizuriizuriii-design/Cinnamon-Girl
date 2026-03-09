# class and objects
class Student: 
    m1 = int(input("Enter mark 1: ")) 
    m2 = int(input("Enter mark 2: ")) 
    m3 = int(input("Enter mark 3: ")) 

    def __init__(self, name, cls, rollno, address): 
        self.name = name 
        self.cls = cls 
        self.rollno = rollno 
        self.address = address 

    def calculate(self): 
        total_sum = self.m1 + self.m2 + self.m3 
        print("Total is:", total_sum) 
        avg = total_sum / 3 
        print("Average is:", avg) 

    def display(self): 
        print("Name:", self.name) 
        print("Class:", self.cls) 
        print("Roll no:", self.rollno) 
        print("Address:", self.address)

p1 = Student("Lavadae", "12", "46", "CBE") 
p1.calculate() 
p1.display()