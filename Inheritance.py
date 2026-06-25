#Parent class
class Employee:
    def __init__(self, name, employee_id):
        self.name = name
        self.employee_id=employee_id

    def get_details(self):
        return f"Name:{self.name}, ID:{self.employee_id}"

    def claculate(self):
        return 3000

#Single Inheritance
class Manager(Employee):
    def __init__(self, name, employee, bonus, stock_bonus):
        super().__init__(self, name, employee_id
        self.bonus=bonus

class SenoirManager(Manager):
    def __init__(self, name, employee_id, bonus, stock_bonus):
        super().__init__(self, name, employee_id, bonus)
        self.stock_bonus = stock_bonus

    def calculate_salary(self):
        return super().calculate_salary()+self.stock_bonus

#Multiple Inheritance(one parent, many children)
class Devoloper(Employee):
    def claculate_salary(self):
        return super().calculate_salary()+10000

class Intern(Employee):
    def claculate_salary(self):
        return super().calculate_salary()+50000

#Multi Level Inheritance(Many parent, single Child)
class NetworkOperator:
    def get_network_role(self):
        return "Maintains internal company network"

class SystemAdmin(Employee, NetworkOperator):#Multiple Inheritance
    def __init__(self, name, employee_id):
        Employee.__init__(self, name, employee_id)

    def calculate_salary(self):
        return super().calculate_salary()+20000

#Hybrid Inheritance (combination more than 1 Inheritance)
class DevOpsEngineer(Devoloper, NetworkOperator): #(Hierarchial + Multiple)
    def calculate_salary(self):
        return super().calculate_salary()+10000

if __name__ = "__main__":
    print("\n---Single Inheritance---")
    m = Manager("Srikanth", 1, 10000)
    print("\n---Multiple Inheritance---")
    sm = SenoirManager("Rohit", 2, 20000, 20000)
    print(sm.get_details(), "| Salary: ", sm.calculate_salary())

    print("\n---Hierarchial Inheritance---")
    dev = Devoloper("Virat", 3)
    intern = Intern("Surya", 4)
    print(dev.get_details(), "| Salary: " dev.calculate_salary())
    print(intern.get_details(),"| Salary: " intern.calculate_salary())

    print("\n---Multiple Inheritance---")
    sa = SystemAdmin("Mohit", 5)
    print(sa.get_details(), "| Salary: " sa.calculate_salary())

    print("\n---Hybrid Inheritance---")
    devops = DevOpsEngineer("Shubam", 6)
    print(devops.get_details(), "| Salary: " devops.calculate_salary())