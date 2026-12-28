#print odd from 1 to 20
for i in range(1 , 21):
    if i % 2 != 0:
        print(i)
    
for i in range(1 , 21 , 2):
    print(i)
    

#table of 57
for i in range(1 , 11):
    print(i * 57)

for i in range(1 , 11):
    print("57 * " , i , " = " , i * 57 )
    

#table of any number
num = int(input("Enter any number : "))
for i in range(1 , 11):
    print(num , "*" , i , "=" , num * i)
    
    
for i in range(1 , 51):
    if i == 15:
        continue
    if i % 3 == 0:
        print(i)
        

a = int(input("Enter the value of a : "))
b = int(input("Enter the value of b : "))
for i in range(1 , 1001):
    if i % a == 0 and i % b == 0:
        print(i)
        break    
print("No number found")