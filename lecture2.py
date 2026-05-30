# string

# str1 = "Nitesh Kumar Chaurasiya"
# str2 = 'Nitesh Kumar Chaurasiya'
# str3 ="""Nitesh Kumar Chaurasiya"""
# str4 ='''Nitesh Kumar Chaurasiya'''
# final_str = str1 +" "+ str2
# print(str1)
# print(str2)
# print(str3)
# print(str4)
# print(str1 + " " + str2)
# print(final_str)
# len1 = len(str1)
# print(len1)

# len4 = len(final_str)
# print(len4)

# indexing..
# str1 = "Nitesh Kumar Chaurasiya"
# print(str1[0])# N
# print(str1[1])# i
# print(str1[5])
# print(str1[-1])
# print(str1[-3])# last third character



# slicing

# str1 = "Nitesh Kumar Chaurasiya"
# print(str1[0:6])# Nitesh
# print(str1[7:12])# Kumar
# print(str1[0:])# full string
# print(str1[:])# full string
# print(str1[::2])# Nts ua huaia

# # negative slicing
# str2 ="nitesh"
# print(str2[-4:-1])

#string functions
# str1 = "nitesh Kumar Chaurasiya"
# print(str1.endswith("iya"))# True #returns true if string ends with substr.
# print(str1.capitalize())# Nitesh kumar chaurasiya #capitalizes first character of string
# print(str1.replace("a","i"))# nitesh Kumir Chaurisiyi #replaces all occurrences of old substring with new substring
# print(str1.find("Kumar"))# 7 #returns index of first occurrence of substring
# print(str1.count("a"))# 4 #returns number of occurrences of substring
# print(str1.split(" "))# ['nitesh', 'Kumar', 'Chaurasiya']
# print(str1.upper())
# print(str1.lower())


#WAP to input user's frist name & print its length.
# frist_name = str(input("enter your frist name: "))
# length = len(frist_name)
# print("length of your frist name is: ", length)

# name ="nitesh"
# print(len(name))

# WAP to input the occurrence of '$' in a string and print the count of it.
# 

#@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@

#Conditional statements
  #Problem 1   
# light = "green"

# if light == "red":
#     print("Stop")
# elif light == "yellow":
#     print("Ready")
# elif light == "green":
#     print("Go")
# else:
#     print("Invalid light color")

# print("end of code")


#Problem 2

# marks = int(input("Enter your marks: "))
# if marks >=90:
#     print("Grade A")
# elif (marks >=80 & marks <=90):
#     print("Grade B")
# elif (marks >=70 & marks <=80):
#     print("Grade C")
# elif (marks >=60 & marks <=70):
#     print("Grade D")
# else:
#     (maeks >=100 & marks <0)
#     print("Invalid marks")


# nesting of if statements
# age = int(input("Enter your age: "))
# # nesting
# if (age >=18):
#     if (age <=60):
#         print("you can driving")
#     else:
#         print("you cannot drive")



#problem 3  Wap to chech if a number entered by the user is odd or even.
# x

# Problem 4 Wap to find the greatest of 3 numbers entered by the user.
# num1 = int(input("Enter first number: "))
# num2 = int(input("Enter second number: "))
# num3 = int(input("Enter third number: "))

# if (num1 >= num2) and (num1 >= num3):
#     print("num1 is greater")
# elif (num2 >= num1) and (num2 >= num3):
#     print("num2 is greater")
# elif (num3 >= num1) and (num3 >= num2):
#     print("num3 is greater")

# Wap to check if a number is a multiple of 7 or not.
number = int(input("Enter a number: "))
if number % 7 == 0:
    print("The number is a multiple of 7")
else:
    print("The number is not a multiple of 7")
        