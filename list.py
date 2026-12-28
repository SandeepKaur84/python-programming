list = [1 , "Hello" , True , 88.6]
print(list)
print(type (list))

#operations of list
# 1. length
print(len(list))

#2. index
print(list[1]) #first index
print(list[-2]) #second last index
print(list[-1]) #last index

#3. Slicing
marks = [99, 98 , 97 , 96]
print(marks[0:])
print(marks[0:3])
print(marks[:])
print(marks[:2])
print(marks[-3:-1])
print(marks[-3:])

#loop
for i in marks:
    print(i)
    
#4. append()
marks.append(50)
print(marks)

#5. insert()
marks.insert(1 , 45)
print(marks)

#6. in
print(50 in marks)
print(1 in marks)

#7. index of a number
print(marks.index(50))

#8. clear
list.clear()
print(list , len(list))

