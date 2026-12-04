from abc import ABC, abstractclassmethod, abstractmethod

class PayrollSystem: 
    def calculate_payroll(self, employees ):
        print("Calculating Payroll")
        print("=====================")
        for employee in employees:
            print(employee)
            print(f'payroll for :{employee["id"]} - {employee["name"]}')
            # print(f'- Check amount: {employee.calculate_payroll()}')
            print('')


class Employees(ABC):
    def __init__(self, id, name):
        self.id = id
        self.name = name
        print("Init base class ")

    @classmethod
    def onlyBaseclassmethod(self):
        print(" Only base class Method ")
        return 

    @abstractmethod
    def calculate_payroll(self):
        print("In Base class method Calulate payroll")
        return 5

class SalaryEmployee(Employees):
    def __init__(self, id, name, salary):
        super().__init__(id, name)
        print("Init derived Class")
        self.salary = salary

    # def onlyBaseclassmethod(self):
    #     pass 

    def calculate_payroll(self):
        print("In Derived class calculate_payroll")
        val = super().calculate_payroll()
        return val + self.salary 


class HourlyEmployee(Employees):
    def __init__(self, id, name, rate, hours):
        super().__init__(id, name)
        self.salary = rate * hours
        
    def calculate_payroll(self):
        return self.salary 

class CommissionEmployee(SalaryEmployee):
    def __init__(self, id, name, salary, commission ):
        super().__init__(id, name, salary)
        self.commission = commission
        
    def calculate_payroll(self):
        fixed = super().calculate_payroll()
        return fixed + self.commission

# employee = Employees("123", "Jigar")

semployee = SalaryEmployee("123", "Jigar", 213123)
semployee.onlyBaseclassmethod()
print(semployee.calculate_payroll())

