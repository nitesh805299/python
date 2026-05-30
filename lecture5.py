 #  loop in python 
 # while loop in python

# count = 1
# while count <= 10:
#     print("hello")
#     count += 1

# print number from 1 to 5.
# count = 1
# while count <= 5:
#     print(count)
#     count += 1


# print number from 10 to 1.
# count = 10
# while count >= 1:
#     print(count)
#     count -= 1

#   # print number from 1 to 100 .
# count = 1
# while count <= 100:5
#     print(count)
#     count += 1

# # print number from 100 to 1.
# count = 100
# while count >= 1:
#     print(count)
#     count -= 1

# print the multiplication table of a number n.
# print the multiplication table of a number n
# count = 1
# number = int(input("Enter the number: "))  # convert input to int
# while count <= 10:
#     print(number * count)
#     count += 1


# # print the elements of the following list using a loop.
# count = 1
# while count <= 10:
#     square = (count * count)
#     count += 1

#     print(square)

# Search for a number X in this tuple using loop.
# num = [1,4,9,16,25,36,49,64,81,100]
# idx = 0
# while idx < len(num):
#     print(num[idx])
#     idx += 1

# heroes = ["ironman","thor","superman","batman"] 
# idx = 0
# while idx < len(heroes):
#     print(heroes[idx])   
#     idx += 1

## 
# num = (1, 4, 9, 16, 25, 36, 49, 64, 81, 100)
# x = 36
# i = 0

# while i < len(num):
#     if num[i] == x:
#         print("found at idx:", i)
#         break   # stop searching once found
#     i += 1
# else:
#     print("not found")


## Break & continue

# i = 1
# while i <= 10:
#     print (i)
#     if (i== 6):
#       break
#     i += 1
 ##

# i = 0
# while i <= 10:
#     if i == 5:
#         i += 1
#         continue #skip
#     print(i)
#     i += 1
# # ##
# i = 0
# while i <= 10:
#     if(i%2 !=0) :
#         i += 1
#         continue #skip
#     print(i)
#     i += 1

# ##
# num = [1,2,3,4,5,6,7]   
# for val in num:
#     print(val) 

# ## 
# tup = (1,2,3,4,56,7,8)
# for num in tup :
#  print(num)

 ##
# str = "niteshkumarchaurasiya"
# for char in str:
#     if (char == 'r'):
#       print("r found")
#       break
#     print(char) 

  ##

# num = [1, 4, 9, 16, 25, 36, 49, 64, 81, 100]
# for el in num:
#        print(el)

 ##
# num = (1, 4, 9, 16, 25, 36, 49, 64, 81,49, 100)
# x = 49
# idx = 0
# for el in num:
#        if (el == x):
#               print("number at idx",idx)
#               break
#        idx += 1


# RENGE FUNCTION

# for i in range(10):
#        print(i)


##
# for i in range(2,10):#range(start,stop)
#     print(i)

##
# for i in range(2,10,2):#range(start,stop,step)
#     print(i)

###
# for i in range(1,101):
#     print(i)

###

# for i in range(100,0,-1):
#     print(i)


##
# n = int(input("enter the num:"))
# for i in range(1,11):
#     print(n*i)

### PASS STATEMENT
## pass is a null statement that does nothing. it is used as a placehilder for future code.
# for el in range(10):
#  pass
# print("next syntex")

# if i>8:
#  pass

###
# ##WAP to find the sum of n natural numbers.
# n = 10
# sum = 0
# for i in range(1, n + 1):
#     sum += i
# print(sum)


##
# n=7
# sum=0
# i=1
# while i<= n:
#     sum +=i
#     i+=1
# print("totle sum:",sum)

## WAP to find the factorial of frist n  number.(using for)
n=5
fact=1
i=1
while i<= n:
    fact= fact*i
    i+=1
print("factirial:",fact)


n = 5
fact = 1
for i in range(1,n+1):
    fact *= i
print(fact)

