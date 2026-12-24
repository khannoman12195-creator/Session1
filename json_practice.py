# import json 

# student = {
#     "name": "Noman",
#     "age": 21,
#     "skills": ["Python", "langchain", "Rag"]
# }

# json_data = json.dumps(student, indent=4)

# print(json_data)



import json

student = {
    "name": "Noman",
    "age": 21,
    "skills": ["Python", "LangChain", "RAG"]
}

json_data = json.dumps(student, indent=4)

print(json_data)


import json

json_data = '{"name": "Noman", "age": 21}'

student = json.loads(json_data)

print(student)
print(student["name"])
print(type(student))



import json

student = {
    "name": "Noman",
    "age": 21,
    "skills": ["Python", "LangChain", "RAG"]
}

with open("student.json", "w") as file:
    json.dump(student, file, indent=4)

print("Data saved successfully!")

with open("student.json", "r") as file:
    data = json.load(file)

print(data)
print(data["name"])