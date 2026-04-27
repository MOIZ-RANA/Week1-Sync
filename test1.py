# You are given a list of student records in this format:
# students = [
#     {"name": "Ali", "gpa": 3.2},
#     {"name": "Sara", "gpa": 2.8},
#     {"name": "Ahmed", "gpa": 3.6},
#     {"name": "Ayesha", "gpa": 3.0}
# ]

# Task:
# Write a function get_honor_students(student_list)
# It should:

# Filter students with GPA greater than 3.0
# Handle errors safely using try/except

# Return only names of honor students
# Bonus:
# Explain what will happen if GPA key is missing in one record and how your code handles it.
students = [
    {"name": "Ali", "gpa": 3.2},
    {"name": "Sara", "gpa": 2.8},
    {"name": "Ahmed" , "gpa": 3.8},
    {"name": "Ayesha", "gpa": 3.0}
]
def get_honour_students(student_list):
    #  return list(filter(lambda x:x["gpa"]>3.0,student_list))
    try:
        for x in student_list:
            if x["gpa"]>3.0:
                print(x.get("name"))
    except KeyError:
        print("A Key is missing")            
get_honour_students(students)
