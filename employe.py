class Employee:
    
    # Constructor to initialize employee details
    def __init__(self, name, emp_id, salary):
        self.name = name
        self.emp_id = emp_id
        self.salary = salary


    def increase_salary(self, amount):
        self.salary += amount
        print(f"Salary increased by ₹{amount} successfully.")


    def display_details(self):
        print("\n--- Employee Details ---")
        print("Employee Name:", self.name)
        print("Employee ID:", self.emp_id)
        print("Current Salary: ₹", self.salary)



emp1 = Employee("Bella", 101, 30000)


emp1.display_details()
emp1.increase_salary(5000)
emp1.display_details()