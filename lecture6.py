# FUNCTION & RECURSION.
# def calc_sum(a, b):
#     result = a + b
#     print(result)
#     return result

# calc_sum(5, 6)
# calc_sum(9,100)

# ### OR
# def calc_sum(a,b):
#     return a+b
# sum = calc_sum(3,8) #11
# print(sum)

###
# def print_hello():
#     print("hello")
# print_hello()   
# print_hello()   
# print_hello() 

#### avg of three number......
# def calc_avg(a,b,c):
#     avg = (a+b+c)/3
#     print(avg)
#     return avg
# calc_avg(3,4,5)

## 
# Function to calculate average of numbers in a list
# def calculate_average(numbers):
#     total = sum(numbers)
#     count = len(numbers)
#     return total / count

# # Main program
# n = int(input("Enter how many numbers: "))

# nums = []
# for i in range(n):
#     val = float(input(f"Enter number {i+1}: "))
#     nums.append(val)

# # Function call
# avg = calculate_average(nums)

# print(f"The average of the entered numbers is: {avg}")

####
# print("nitesh",end =" ")
# print("kumar")


## DEFULT VALUE....
### defult value main ki aap koi value nahi denge to bhi ve pahle ka value use kar lega .

# def cal_prod(a=3,b=6):
#     mul=a*b
#     print(mul)
#     return mul
# cal_prod(a=7,b=8)

###
##  problem1:- Wap to print the length of a list.
# my_list = [1, 2, 3, 4, 5, 6, 78, 9, 5]
# print(len(my_list))

 ## secend methord
# my_list = [1, 2, 3, 4, 5, 6, 78, 9, 5]
# def print_len(list):
#     print(len(list))

# print_len(my_list)  

 

## problem :-2 WAP to print the element of a list in a single line.(list is the parameter) 
# my_list = [1, 2, 3, 4, 5, 6, 78, 9, 5]

# def print_list(list):
#     for item in list:
#         print(item," ",end="")
# print_list(my_list)        

## WAP to find the factorial of n.(n is the parameter)
# n = int(input("enter the number:"))
# fact =1
# for i in range (1,n+1):
#     fact = fact * i
# print(fact)
# i +=1
# ## second methord.... 
# n = int(input("enter the number:"))
# def cal_fact(n):
#     fact = 1
#     for i in range(1,n+1):
#         fact *= 1
#         print(fact)
# cal_fact()        

## WAP to convert USD to INR
# def converter(usd_val):
#     inr_val = usd_val*83
#     print(usd_val,"USD=",inr_val,"INR")

# converter(4345)

### RECURSION
## when function call itself repeatedly..
# def show(n):
#     if n == 0:
#         return
#     print(n)
#     show(n-1)

# show(5)
## WAP to find the factorial of a number..
# def cl_fact(n):
#     if (n == 0 or n == 1):
#         return 1
#     else:
#         return n* cl_fact(n-1)
    
 

# print(cl_fact(6))

## write a resursion function to calculate the sum of frist n natural number.
# def cal_sum(n):
#     if n == 0:
#         return 0
#     return cal_sum(n - 1) + n

# # function call
# total = cal_sum(5)

# # print result
# print(total)


### write a recursive function to print all element in a list..
# def print_list(lst, idx):
#     if idx == len(lst):
#         return
#     print(lst[idx])
#     print_list(lst, idx + 1)

# count = [1, 2, 3, 45, 6, 7, 78]
# print_list(count, 0)



