name = input("Enter employee name: ")
type1 = type(name)
print(f"  Data type: {type1}")
id = int(input("Enter employee id: "))
type2 = type(id)
print(f"  Data type: {type2}")
salary = float(input("Enter salary: "))
type3 = type(salary)
print(f"  Data type: {type3}")
department = input("Enter department: ")
type4 = type(department)
print(f"  Data type: {type4}")
active = bool(input("Is the employee active? (yes/no): "))
type5 = type(active)
print(f"  Data type: {type5}")
print("                       ")
print("--- Employee Details---")
print(f"Name       : {name}")
print(f"Id         : {id}")
print(f"Salary     : {salary}")
print(f"Department : {department}")
print(f"Active     : {active}")


# returns
# Enter employee name: Priya Singh
#   Data type: <class 'str'>
# Enter employee id: 1002
#   Data type: <class 'int'>
# Enter salary: 52000.75
#   Data type: <class 'float'>
# Enter department: IT
#   Data type: <class 'str'>
# Is the employee active? (yes/no): yes
#   Data type: <class 'bool'>
                               
# --- Employee Details---
# Name       : Priya Singh
# Id         : 1002
# Salary     : 52000.75
# Department : IT
# Active     : True
