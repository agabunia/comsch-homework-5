import json
import requests

# Exc 1
# SELECT ProductName, CategoryID, Unit, Price 
# FROM Products
# WHERE Price BETWEEN 18 AND 25
# ORDER BY Price DESC;

# Exc 2
# SELECT *
# FROM OrderDetails
# WHERE Quantity IN (12, 15)
# ORDER BY Quantity ASC, OrderID ASC;


# Exc 3
# raw_json = '''
# [
#     {"id": 1, "price": 50},
#     {"id": 2, "price": 200},
#     {"id": 3, "price": 150}
# ]
# '''


# parced_json = json.loads(raw_json)
# print(parced_json)

# selected_item = [p["id"] for p in parced_json if p["price"] > 100]
# print(selected_item)


# Exc 4
# raw_json = '''
# {
#     "company": {
#         "departments": [
#             {"name": "IT", "employees": [{"name": "Ana"}, {"name": "Beka"}]},
#             {"name": "HR", "employees": [{"name": "Nino"}]}
#         ]
#     }
# }
# '''

# parced_json = json.loads(raw_json)

# for department in parced_json["company"]["departments"]:
#     for employee in department["employees"]:
#         print(f"Employee: {employee['name']}, Department: {department['name']}")


# Exc 5
# raw_json = '''
# [
#     {"name": "Ana", "grades": [90, 80, 95]},
#     {"name": "Beka", "grades": [70, 85, 88]},
#     {"name": "Nino", "grades": [100, 95, 99]}
# ]
# '''

# parced_json = json.loads(raw_json)
# print(parced_json)

# average_grades = {}

# for student in parced_json:
#     average_grade = sum(student["grades"])/len(student["grades"])
#     average_grades[student["name"]] = average_grade

# top_student = max(average_grades, key=average_grades.get)
# print(f"Top student: {top_student} with average grade: {average_grades[top_student]}")


# Exc 6
# raw_json = '''
# {
#     "companies": [
#         {
#             "name": "TechCorp",
#             "employees": [
#                 {"name": "Ana", "salary": 3000},
#                 {"name": "Beka", "salary": 4500}
#             ]
#         },
#         {
#             "name": "SoftPlus",
#             "employees": [
#                 {"name": "Nino", "salary": 5000},
#                 {"name": "Giorgi", "salary": 2500}
#             ]
#         }
#     ]
# }
# '''

# parced_json = json.loads(raw_json)

# selected_employees = []

# for company in parced_json["companies"]:
#     for employee in company["employees"]:
#         employee_info = {}
        
#         if employee["salary"] > 4000:
#             employee_info["employee"] = employee["name"]
#             employee_info["company"] = company["name"]
#             employee_info["salary"] = employee["salary"]
        
#             selected_employees.append(employee_info)

# print(selected_employees)


# Exc 7
# url = "https://jsonplaceholder.typicode.com/users"

# response = requests.get(url)

# users = response.json()

# first_user_name = users[0]["name"]
# print(first_user_name)

# Exc 8
# url = "https://jsonplaceholder.typicode.com/posts"

# payload = {
#     "title": "Test",
#     "body": "Hello World",
#     "userId": 5
# }

# response = requests.post(url, json=payload)

# if response.status_code == 201:
#     print(response.json())
# else:
#     print(f"Failed: {response.status_code}")


# Exc 9
# url = "https://jsonplaceholder.typicode.com/todos"

# response = requests.get(url)

# todos = response.json()

# incomplete_tasks = []

# for todo in todos:
#     if todo["completed"] == False:
#         incomplete_tasks.append(todo)

# print(len(incomplete_tasks))


# Exc 10
# url_posts = "https://jsonplaceholder.typicode.com/posts"
# url_users = "https://jsonplaceholder.typicode.com/users"

# response_posts = requests.get(url_posts)
# posts = response_posts.json()

# response_users = requests.get(url_users)
# users = response_users.json()

# users_by_id = {user["id"]: user["name"] for user in users}

# for post in posts:
#     user_id = post["userId"]
#     user_name = users_by_id.get(user_id)
#     print(f"Post ID: {post['id']}, User Name: {user_name}")
