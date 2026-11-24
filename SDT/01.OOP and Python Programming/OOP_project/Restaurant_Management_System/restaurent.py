from menu import Menu

class Restaurent:
    def __init__(self,name):
        self.name = name
        self.employees = []
        self.menu = Menu()

    def add_employee(self,employee):
        self.employees.append(employee)
    
    def view_employee(self):
            print("Employee List!")
            for emp in self.employees:
                print(f"name : {emp.name} \nemail: {emp.email}\nphone: {emp.phone}\naddress: {emp.address} \n")
    
