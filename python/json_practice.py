import json

student = {"name " :"vedant","age":"22"}

data = json.dumps  (student,indent=4) # indent = 4  you will the indentation of four
print(data)
print(type(data))

# dumps returns the json string

employee = {
    "name":"ram",
    "age":22,
    "salary":"3000"
}

with open("employee.json",'w') as file:
    json.dump(employee,file,indent = 4)  # dump fucntion write ibject of python in json file

with open("employee.json",'r') as f:
   data = json.load(f)
   print(data)
   print(type(data))  # load is for readind file


json_string ='''{
   "name":"vedant",
   "age":22}'''

data = json.loads(json_string)
print(data)