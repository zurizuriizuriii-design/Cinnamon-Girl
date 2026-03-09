# constructor overloading
class Rectangle: 
    def __init__(self, length=1, breadth=1): 
        self.length = length 
        self.breadth = breadth 

    def area(self): 
        area_rect = self.length * self.breadth 
        print("Area of the rectangle is:", area_rect) 

rect1 = Rectangle() 
rect2 = Rectangle(5) 
rect3 = Rectangle(5, 10) 
rect1.area() 
rect2.area() 
rect3.area()