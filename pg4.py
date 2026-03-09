# count objects
class Counter: 
    count = 0  

    def __init__(self): 
        Counter.count += 1 

    def display_count(self): 
        print("Current number of objects:", Counter.count) 

obj1 = Counter() 
obj2 = Counter() 
obj3 = Counter() 
obj4 = Counter() 
obj4.display_count()