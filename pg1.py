# LArgest num in a list 
# Method 1 
a=[20,44,96,43,17] 
largest=a[0] 
for i in a: 
    if i>largest: 
        largest=i 
print(largest)

# method 2
a=[20,44,96,43,17] 
a.sort() 
largest=a[-1] 
print(largest) 
