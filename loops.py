# range function 
nums = range(5)
print(nums)

# while loop 
i = 1
while i <= 5:
    print (i)
    print("Hi")
    i += 1 
    
j = 5
while j >= 1:
    print(j * "*")
    j -= 1


# for loop 
for i in range(1,6):
    print(i)
    
#print only even nums -> 1-10
for i in range(1,11):
    if i % 2 == 0:
        print(i)
    
for i in range(2,11,2):
    print(i)
    
# break & continue
for i in range(1,51):
    if i == 21:
        break
    if i % 3 == 0:
        print(i)
        
for i in range(3,51, 3):
    if i == 21:
        break
    print(i)