# getter setter methods
class Person: 
    def greater(self): 
        self.age = int(input("Enter age of a person: ")) 

    def setter(self): 
        if self.age < 0: 
            print("Age cannot be negative") 
        else: 
            print("Age of the person is", self.age) 

p = Person() 
p.greater() 
p.setter()