# f =open("demo.txt","r")
# data =f.read()
# print(data)
# print(type(data))
# f.close()

###2 use readline.
# f =open("demo.txt","r")
# line1 =f.readline()
# print(line1)
# line2 =f.readline()
# print(line2)
# line3 =f.readline()
# print(line3)
# f.close()

#### Write mode.
# f = open("demo.txt","w")

# f.write(" i want to read today python of 7 lecture from the platfrom apnacollege")

# f.close()
### used append mode...
# f = open("demo.txt","a")
# f.write("\nscjksdfksdf ")
# f.close()

# ## used R+
# f = open("demo.txt","r+")
# f.write("a")
# print(f.read())
# f.close()

## used W+

# f = open("demo.txt","w+")
# f.write("ashadfkjd")
# print(f.read())
# f.close()


### WITH sytex
# with open("demo.txt","r") as f:
#    data = f.read()
#    print(data)
####################
# with open("demo.txt","w") as f:
#    data = f.write( "new data")
#    print(data)

### DELETING A FILE...
# import os
# os.remove("demo.txt")

## problem 1 WAP Create a new file "practise.txt" using python. Add the following data in it.
## hi everyone 
## we are learning file i/o
## using java 
## i like programming in java 

# f = open("sample.txt","w")
# f.write("hi everyone \n we are learning file i/o \n using java \n i like programming in java ")
# f.close()

##WAF that replace all occurrences of "java" with "python" in above file.
# f = open("sample.txt","r")
# data = f.read()
# print(data)

# new_data=data.replace("java","python")
# print(new_data)
# f.close()

## search if the word "learning"exists in the file or not


# with open("sample.txt", "r") as f:
#      data = f.read()   # read() with parentheses
# word = "learning"
# if (data.find(word) != -1):
#     print("found")
# else:
#     print("not found") 

##
# def check_for_word():
#     with open("sample.txt", "r") as f:
#         data = f.read()   # file content read()

#     word = "learning"
#     if word in data:
#         print("found")
#     else:
#         print("not found")

# check_for_word()

# def check_for_line():
#     word = "learning"
#     data = True
#     line_no = 1
#     with open("sample.txt","r") as f:
#         while data:
#            data= f.readline()
#            if(word in data):
#                print(line_no)  
#                return
#            line_no +=1
#     return -1
# check_for_line()              
        
## from a file containing numbers separated by comma,print the count of even numbers.





