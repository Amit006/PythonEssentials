employees : list[dict[str, str | int]] = [
  { "employee_name": "Amit",   "salary": 2000, "department": "IT",        "employee id": 2 },
  { "employee_name": "Priya",  "salary": 2500, "department": "HR",        "employee id": 1 },
  { "employee_name": "Rahul",  "salary": 3200, "department": "Finance",   "employee id": 3 },
  { "employee_name": "Sneha",  "salary": 2800, "department": "IT",        "employee id": 4 },
  { "employee_name": "Vikram", "salary": 4000, "department": "Sales",     "employee id": 5 },
  { "employee_name": "Anjali", "salary": 3500, "department": "Marketing", "employee id": 6 },
  { "employee_name": "Karthik","salary": 2200, "department": "Support",   "employee id": 7 },
  { "employee_name": "Neha",   "salary": 4500, "department": "IT",        "employee id": 8 },
  { "employee_name": "Rohit",  "salary": 3000, "department": "Finance",   "employee id": 9 },
  { "employee_name": "Divya",  "salary": 2700, "department": "HR",        "employee id": 10 }
]


class Employee:
    def __init__(self, employee_name, salary, department, employee_id):
        self.employee_name = employee_name
        self.salary = salary
        self.department = department
        self.employee_id = employee_id



    def get_employee(self) -> dict[str, str | int]:
        return {
            "employee_name": self.employee_name,
            "salary": self.salary,
            "department": self.department,
            "employee_id": self.employee_id
        }



class  fetchEmployee:

    def __init__(self, employees: list[dict[str, str | int]]):
        self.employees = employees


    def getEmpData(self) -> list[Employee]:
        return [Employee(emp["employee_name"], emp["salary"], emp["department"], emp["employee id"]) for emp in self.employees]


class filterCondition:
    
    def __init__(self, condition):
        self.condition = condition
        
    def evaluate(self, emp) -> bool:
        return bool(eval(self.condition, {__builtins__: None} , vars(emp)))


EmployeeData = fetchEmployee(employees)


print([ emp.get_employee() for emp in EmployeeData.getEmpData() if emp.salary > 1000 and emp.department == "IT"])

rule = filterCondition("salary > 2000 and department == 'IT'")

print([emp.get_employee() for emp in filter(rule.evaluate, EmployeeData.getEmpData())])

