# List in Python
# list is a collection of items which are ordered and changeable. It allows duplicate members.
# marks = [34.4,45.5 ,56.6,67.7,78.8]
# print(marks)
# print(type(marks))

# student = ["nitesh", 23, 5.6, "male"]
# print(student)
# print(type(student))
# student[0] ="Nitesh Kumar Chaurasiya"
# print(student)

# marks = [34,45,55,66,67,76,54,36,77,88]
# print(marks[1:5])
# print(marks[1:])
# print(marks[:5])
# print(marks[::2])
# print(marks[1:5:2])

# print(marks[-3:-1])

# List Methods

# list =[1,2,9,8,1,3,4,5,6]
# #list.append(7)
# # print(list)
# # list.reverse()
# # print(list)
# # list.sort()
# # print(list)
# # list.sort(reverse=True)
# # print(list)
# # list.insert(1,0)
# print(list)
# list.remove(9)
# print(list)
# list.pop(2)
# print(list)

# Tuple in Python
# tuple is a collection of items which are ordered and unchangeable. It allows duplicate members
# tup = (1,2,3,4,5,1,1)
# print(tup)
# print(type(tup))
# print(tup[0])
# tup.index(1)
# print(tup.index(1))
# tup.count(1)
# print(tup.count(1))
# tup.__add__((6,7,8))
# print(tup.__add__((6,7,8)))
# tup.
# ##slicing
# print(tup[1:4])
# ####tup[0] = 9 # TypeError: 'tuple' object does not support item assignment
# tup =(1,)# single element tuple
# print(tup)
# print(type(tup))

# tup =(1)
# print(tup)
# print(type(tup))


## problem : 1:- WAP to ask the user to enter names of thier 3 faverate movies & store in a list.
# movies = []
# for i in range(3):
#     movie = input("enter the name of your faverate movie: ")
#     movies.append(movie)
# print(movies)

# ### second methords
# movies = [input("enter the name of your faverate movie: ") for i in range(3)]
# print(movies)

# ## third methords
# movies = []
# for i in range(3):
#     movies.append(input("enter the name of your faverate movie: "))
# print(movies)

## problem : 2:- WAP to check if a list cintains a palindrome of elements 
# list =[1,2,3,2,1]
# ###list =[1,2,3,4,5]
# print(list)
# list_copy = list.copy()

# list_copy.reverse()

# if list == list_copy:
#     print("list is palindrome")
# else:
#     print("list is not palindrome")


### problem : 3:- WAP to count the number of student with the "A" grade in the following tuple.
# grades = ("A","B","C","A","D","A","B")
# count = grades.count("A")
# print("number of student with A grade is: ", count)

### problem : 4:- Stone the above value in the list & sort them from "A"to "D".
# list = ["A","B","C","A","D","A","B"]
# list.sort()
# print(list)
