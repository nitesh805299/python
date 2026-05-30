### Object oriented progaming in python...
## class is a blueprint for creating objects.

# ##
# class student:
#     Name = "karan"


# ## creating object (instance)
# s1=student()
# print(s1.Name)


# class car:
#     color = "blue"
#     brand = "mercedes"


# car1 = car()

# print(car1.color)
# print(car1.brand)

# ## constructor.....
# class student:
#     # defult constructor
#     def __init__(self):
#         pass
   #parameterized constructors
# def __init__(self, name,mark):
#         self.name  = name
#         self.mark= mark
#         print("adding new student in databass...")

# s1 = student("nitesh",97)  
# print(s1.name,s1.mark)  


# s2= student("arjun",89)
# print(s2.name,s1.mark)


##@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@


## class & instance Attributes

# class student:
#     college_name = "akgec"

#     def __init__(self, name, mark):
#         self.name = name
#         self.mark = mark
#         print("adding new student databasss...")

# # creating object
# s1 = student("nitesh", 97)
# print(s1.name, s1.mark)


## methords
# class student:

#     def __init__(self, name, mark):
#         self.name = name
#         self.mark = mark
#         print("adding new student databasss...")

#     def hello(self):
#         print("hello", self.name)
#     def get_mark(self):
#         return self.mark


# creating object
# s1 = student("nitesh", 97)
# print(s1.name, s1.mark)

# # call the method
# s1.hello()
# print(s1.get_mark())

## problem  :---- 
## create student class that takes name and marks of 3 subject as arguments inn construction then create a method to print the average.
# class student:

#     def __init__(self, name, mark1, mark2, mark3):
#         self.name = name
#         self.mark1 = mark1
#         self.mark2 = mark2
#         self.mark3 = mark3
        
#     def average(self):
#         avg = (self.mark1 + self.mark2 + self.mark3) / 3
#         print("Average marks of", self.name, "is", avg)

# # creating object
# s1 = student("karan", 98, 97, 96)

# # calling method
# s1.average()

### second trick
# class student:
#     def __init__(self, name, marks):
#         self.name = name
#         self.marks = marks

#     def get_avg(self):
#         total = 0
#         for val in self.marks:
#             total += val
#         avg = total / len(self.marks)
#         print("hi", self.name, "your avg score is:", avg)


# s1 = student("karan", [98, 97, 95])
# s1.get_avg()

# s1.name=("ironman")
# s1.get_avg()


## static methods







### create account class with 2 attributes - balance & account no.
### create methords for debit, cridit & printing the balance.
class Account:
    def __init__(self, bal, acc):
        self.balance = bal
        self.account_no = acc

    # debit method
    def debit(self, amount):
        self.balance -= amount
        print("Rs.", amount, "was debited")
        print("total balance =", self.get_balance())

    def credit(self, amount):
        self.balance += amount
        print("Rs.", amount, "was credited")
        print("total balance =", self.get_balance())

    def get_balance(self):
        return self.balance


# creating object
acc1 = Account(10000, 12345)

print("Initial Balance:", acc1.get_balance())
print("Account No:", acc1.account_no)

# demo
acc1.debit(2000)
acc1.credit(1500)


      





    
        



        




   