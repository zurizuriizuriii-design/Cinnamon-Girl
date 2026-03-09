# multiple inheritance
class Product: 
    def __init__(self, pname, price): 
        self.pname = pname 
        self.price = price 

class Customer: 
    def __init__(self, cname): 
        self.cname = cname 

class Order(Customer): 
    def __init__(self, cname): 
        super().__init__(cname) 
        self.products = [] 

    def add_product(self, pname, price): 
        product = Product(pname, price) 
        self.products.append(product) 

    def show_order(self): 
        print("\nCustomer name:", self.cname) 
        print("Ordered products:") 
        total = 0 
        for p in self.products: 
            print(f"{p.pname} = ${p.price}") 
            total += p.price 
        print("Total amount: $", total) 

cname = input("Enter customer name: ") 
order = Order(cname) 

n = int(input("How many products do you want to add? ")) 
for i in range(n): 
    pname = input(f"Enter product {i+1} name: ") 
    price = int(input(f"Enter product {i+1} price: ")) 
    order.add_product(pname, price) 

order.show_order()