class Employee:
    def __init__(self, name, base_salary):
        self.__name = name
        self.__base_salary = base_salary

    @property
    def name(self):
        return self.__name

    @property
    def base_salary(self):
        return self.__base_salary

    def monthly_pay(self):
        """Base method to be overridden by subclasses."""
        return self.base_salary

class FullTimeEmployee(Employee):
    def __init__(self, name, base_salary, bonus):
        super().__init__(name, base_salary)
        self.__bonus = bonus

    def monthly_pay(self):
        return self.base_salary + self.__bonus

class PartTimeEmployee(Employee):
    def __init__(self, name, hourly_rate, hours_worked):
        super().__init__(name, 0) 
        self.__hourly_rate = hourly_rate
        self.__hours_worked = hours_worked

    def monthly_pay(self):
        return self.__hourly_rate * self.__hours_worked

def compute_total_payroll(employees_list):
    total = 0
    for employee in employees_list:
        total += employee.monthly_pay()
    return total

emp1 = FullTimeEmployee("Abdelouahed", 5000, 1000)
emp2 = PartTimeEmployee("Ahmed", 20, 120)

employees = [emp1, emp2]
print(f"Total Payroll: ${compute_total_payroll(employees)}")