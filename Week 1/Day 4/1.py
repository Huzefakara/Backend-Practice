# num = range(1 ,6)
# for i in num:
#     print(i)


# count = 1
# while count <= 5:
#     print(count)
#     count += 1

# num = range(0 ,11 , 2)
# for i in num:
#     print(i)

# names = ["Ali", "Sara", "John"]
# for i in names:
#     print(i)


# count = 5
# while count>0:
#     print(count)
#     count=count-1

# fruits = ["apple", "banana", "mango"]
# for i in fruits:
#     print(i)

# num = range(10 , 0 , -1)
# for i in num:
#     print(i)

# password = "python123"
# Enter = input("Please enter your password: ")

# while Enter != password:
#     print("Wrong password, try again.")
#     Enter = input("Please enter your password: ")

# print("Passed")


# num = range(1 , 6)
# for i in num:
#     print(i)

# count = 5
# while count > 0:
#     print(count)
#     count = count -1


# student = {
#     "name": "Huzefa",
#     "age": 20,
#     "city": "Pune"
# }

# print(len(student))

# student = {
#     "name": "Huzefa",
#     "age": 20,
#     "city": "Pune"
# }

# # for i in student.values():
# #     print(i)

# for i , value in student.items():
#     print(i)


# fruits = ["apple", "banana", "mango"]

# for i , fruit in enumerate(fruits , start=1):
#     print(i , fruit)


# subjects = ["Math", "Science", "English", "History"]
# print("Total Subjects:" , len(subjects))
# for i , sub in enumerate(subjects , start=1):
    
#     print(i , sub)



# student = {
#     "name": "Huzefa",
#     "age": 20,
#     "city": "Pune"
# }
# for i, (key, value) in enumerate(student.items(), start=1):
#     print(i, key, value)



# tickets = {
#     101: "Open",
#     102: "Closed",
#     103: "Open",
#     104: "Pending"
# }
# print("Total Tickets:", len(tickets))
# for i , (key , value) in enumerate(tickets.items() , start=1):
#     print(i , key , value )


# for i in range(1 , 11):
#     if i<5:
#         print(i)
#     else:
#         break


# for i in range(1 , 6):
#     if i == 3:
#         continue
#     print(i)




# Topic: Counter

# numbers = [10, 20, 30, 40, 50]
# counter = c = 0
# for i in numbers:
#     c = c + 1
# print(c)


# Topic: Accumulation
# numbers = [10, 20, 30, 40]
# total = 0
# for i in numbers:
#     total= total+i

# print(total)



# Topic: Counter + continue
# numbers = [1, 2, 3, 4, 5, 6]
# count = 0
# for i in numbers:
#     if i%2!=0:
        
#         count = count +1
#     else:
#         continue
        
# print(count)

# Topic: Accumulation + continue
# numbers = [10, -5, 20, -2, 30]
# total = 0
# for i in numbers:
#     if i > 0:
#         total = total +i
#     else:
#         continue

# print(total)





# Topic: break + Counter
# numbers = [2, 4, 6, 7, 8, 10]
# count = 0
# for i in numbers:
#     if i%2==0:
#         count=count+1
#     else:
#         break
# print(count)


# Topic: Accumulation + break
numbers = [10, 20, 30, -5, 40, 50]
total=0
for i in numbers:
    if i<0:
        total = total+i
    else:
        break
print(total)