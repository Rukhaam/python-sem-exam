# # # student = {
# # #     "name": "Alex",
# # #     "age": 21,
# # #     "marks": 95
# # # }

# # # print(student['name'])



# # # data = [
# # #     ("name", "Alex"),
# # #     ("age", 21),
# # #     ("marks", 95)
# # # ]

# # # student = dict(data)
# # # print(student)

# # # student = {
# # #     "name": "Alex",
# # #     "age": 21,
# # #     "marks": 95
# # # }

# # # removed = student.pop("age")

# # # print("Removed:", removed)
# # # print(student)

# # # del student["marks"]

# # # print(student)
# # # student.clear()
# # # print(student)

# # # student = {
# # #     "name": "Alex",
# # #     "age": 21,
# # #     "marks": 95
# # # }

# # # for key in student:
# # #     print(key)

# # # for value in student.values():
# # #     print(value)



# # # students = {
# # #     101: {
# # #         "name": "Alex",
# # #         "marks": 90
# # #     },

# # #     102: {
# # #         "name": "John",
# # #         "marks": 85
# # #     }
# # # }

# # # print(students[101]["name"])
# # # print(students[102]["marks"])

# # # for roll, details in students.items():
# # #     print(roll, details["name"], details["marks"])



# # # student = {
# # #     "name": "Alex",
# # #     "age": 21
# # # }

# # # print("name" in student)
# # # print("marks" in student)
# # # print("Alex" in student.values())    



# # # squares = {
# # #     x: x ** 2
# # #     for x in range(1, 6)
# # # }

# # # print(squares)






# # di_ct = {
# #      "name": "Rukhaam",
# #      "age" : 21,
# #      "marks": 100
      
# # }

# # di_ct.update({
# #      "branch" : "CSE",
      
# # })
# # print(di_ct)
# # reference  = di_ct.copy()
# # reference.update({
# #      "age" : 22,    
# # })
# # print(reference)
# # print(di_ct)
# # age =di_ct.get("age")
# # print(age)

# # reference.clear()
# # del reference


# # students = {
# #     101: {
# #         "name": "Alex",
# #         "marks": 90
# #     },

# #     102: {
# #         "name": "John",
# #         "marks": 85
# #     }
# # }

# # print(students[101]["name"])
# # print(students[102]["marks"])


# # for roll, details in students.items():
# #     print(roll, details["name"], details["marks"])



# # topper = max(students, key=lambda roll: students[roll]["marks"])
# # print('Topper',topper)
# # print("marks",students[topper]["marks"])

# students = {
# 101:{
#     "name": "Alex",
#     "marks": 90
# },
# 102: {
#     "name": "John",
#     "marks": 85
# }
# }

# for  roll ,details in students.items(): 
#       val =list(details.values())
#       dict1  =dict(zip(["name","marks"],val))
#       print(roll, dict1)
