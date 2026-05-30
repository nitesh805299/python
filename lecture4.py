#### Dictionaries in Python
# A dictionary is a collection of key-value pairs which are unordered, changeable and indexed.


# info ={
#     "name":"Nitesh KUmar Chaurasiya",
#     "age":19,
#     "branch":"Computer Science",
#     "hobbies":["coding","gaming","traveling"],
#     "subjects":("Maths","Physics","Chemistry"),
#     "is_student":True,
#     "marks":{"Maths":90,"Physics":85,"Chemistry":88}
# }

# print(info)
# print(type(info))
# print(info["name"])
# print (type(info["hobbies"]))
# print (type(info["subjects"]))
# print (type(info["marks"]))
# info["name"] = "Nitesh Kumar " #update value
# info["village"] = "Bihar" # add new key-value pair
# print(info)

#### nested dictionary
# students = {
#     "student1": {
#         "name": "Nitesh",
#         "branch": "Computer Science",
#         "marks": {
#             "Maths": 90,
#             "Physics": 85,
#             "Chemistry": 88
#         }
#     }, # <---second student info..
#     "student2": {
#         "name": "Rahul",
#         "branch": "Mechanical Engineering",
#         "marks": {
#             "Maths": 80,
#             "Physics": 75,
#             "Chemistry": 78
#         }
#     },
#     "student3": {
#         "name": "priya",
#         "brancj": "Electrical Engineering",
#         "marks":{
#             "maths":99,
#             "physics":95,
#             "chemistry":98
#         }

# }
# }
# print(students)
# print(students["student3"]["marks"]["maths"])
# print(students.keys())
# print(list(students.keys()))
# print(len(list(students.keys())))

### Dictionary Methods
# students = {
    
#         "name": "Nitesh",
#         "branch": "Computer Science",
#         "marks": {
#             "Maths": 90,
#             "Physics": 85,
#             "Chemistry": 88
#         }

# }
# print(students)
# print(students.keys()) # Print all keys
# print(list(students.keys())) # Print all keys in a list format
# print(list(students.values())) # Print all values in a list format
# print(students["student1"].keys())  # Print keys of student1
# print(students.items())  # Print all key-value pairs in tuples format
# pairs = list(students.items())
# print(type(pairs)) # <class 'list'>
# print(pairs[1])
# students.update({"city":"Patna"}) # Update the dictionary with new key-value pair
# print(students)
# # print(students["name2"])# KeyError: 'name2' because there is no key named 'name2' in the dictionary.
# print(students.get("name2")) # None because there is no key named 'name2' in the dictionary.


#@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@

## SET IN PYTHON...............
## set is the collection of unique elements which are unordered and unindexed.

# collection = {1,2,3,4,56,7,8,"hellow",1,2,3} # duplicate values will be removed
# print(collection)
# print (type(collection))
# print(len(collection)) # length of the set
# print(1 in collection) # check if 1 is present in the set

## SET METHODS>>>>>>>>

# collection = set()# empty set
# collection.add(1)
# collection.add(2)
# collection.add("hello")
# print(collection)
# collection.remove(1) # remove 1 from the set
# print(collection)
# # collection.add([3,4,5,5]) # TypeError: unhashable type: 'list' because list is mutable and cannot be added to a set.
# # print(collection)
# collection.add((3,4,5,6,7,8)) # tuple is immutable and can be added to a set.
# print(collection)
# # collection.Add({"key":"value"}) # TypeError: unhashable type: 'dict' because dictionary is mutable and cannot be added to a set.
# # print(collection)
# print(len(collection)) # length of the set
# collection.clear() # clear the set
# print(collection)
# collection.add("C")
# collection.add("C++")
# collection.add("Python")
# collection.add("backend")
# collection.add("frontend")
# collection.add("fullstack")
# collection.add("java")

# print(collection)
# print(collection.pop()) # remove and return an arbitrary element from the set
# print(collection.pop()) # remove and return an arbitrary element from the set
# print(collection.pop()) # remove and return an arbitrary element from the set
# print(collection.pop()) # remove and return an arbitrary element from the set


#### set union, intersection and difference
# set1 = {1,2,3,4,5}
# set2 = {4,5,6,7,8}
# print(set1)
# print(set2)
# print(set1.union(set2)) # union of set1 and set2
# print(set1.intersection(set2)) # intersection of set1 and set2
# print(set1.difference(set2)) # difference of set1 and set2
# print(set2.difference(set1)) # difference of set2 and set1


# prblem 1

#store following word meaning in apythin dictionary:
# table:"apiece of furniture","list of fact & fingures"
# # cat : " a small animal"
# dist = {
#     "table": ["a piece of furniture", "list of facts & figures"],
#     "cat": ["a small animal"]
# }


#problem 2
# # you are given a list of subjects. Assume one clessroom is requiresd FOR 1 SUBJECT.HOW MANY CLESS ARE NEEEDED BY LL STUDENTS.
# subjects = ["python","java","C++","python","COA","java","python","java","C++","python","COA","java"]
# unique_subjects = set(subjects) # convert list to set to get unique subjects
# print(unique_subjects)
# print(len(unique_subjects)) # number of unique subjects which is equal to number of classrooms needed


#
# problem 
#WAP to enter marks of 3 subjects from the user and store them in a dictionary where subject name is the key and marks is the value. Then print the dictionary.
# marks = {}
# print(marks)
# marks.update({"maths": "90"}) # update the dictionary with new key-value pair
# marks.update({"physics": "85"}) # update the dictionary with new key-value pair
# marks.update({"chemistry": "88"}) # update the dictionary with new key-value pair
# print(marks)

## problem 4
#Figure out the store 9 & 9.0 as separate value in the set.
set_values = {9, "9.0"} # 9 and "9.0" are different values because 9 is an integer and "9.0" is a string.
print(set_values)


values= {
    ("float", 9.0),
    ("int", 9)
}
print(values)