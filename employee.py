# Q8: Employee base class and Manager derived class with method overriding

class Employee:
    def _init_(self, emp_id, name, base_salary):
        """Initialize employee with ID, name, and base salary"""
        self.emp_id = emp_id
        self.name = name
        self.base_salary = base_salary
    
    def calculate_salary(self):
        """Calculate total salary (base salary only for regular employees)"""
        return self.base_salary
    
    def display_info(self):
        """Display employee information"""
        print(f"\nEmployee ID   : {self.emp_id}")
        print(f"Name          : {self.name}")
        print(f"Base Salary   : ₹{self.base_salary:,.2f}")
        print(f"Total Salary  : ₹{self.calculate_salary():,.2f}")


class Manager(Employee):
    def _init_(self, emp_id, name, base_salary, team_size, performance_rating):
        """Initialize manager with additional attributes"""
        super()._init_(emp_id, name, base_salary)
        self.team_size = team_size
        self.performance_rating = performance_rating
    
    def calculate_salary(self):
        """Override method to include managerial incentives"""
        # Base salary
        total = self.base_salary
        
        # Team management incentive (₹5000 per team member)
        team_incentive = self.team_size * 5000
        total += team_incentive
        
        # Performance bonus (percentage of base salary)
        if self.performance_rating >= 4.5:
            performance_bonus = self.base_salary * 0.20  # 20% bonus
        elif self.performance_rating >= 3.5:
            performance_bonus = self.base_salary * 0.15  # 15% bonus
        elif self.performance_rating >= 2.5:
            performance_bonus = self.base_salary * 0.10  # 10% bonus
        else:
            performance_bonus = 0
        total += performance_bonus
        
        return total
    
    def display_info(self):
        """Override method to show manager-specific information"""
        print(f"\nManager ID          : {self.emp_id}")
        print(f"Name                : {self.name}")
        print(f"Base Salary         : ₹{self.base_salary:,.2f}")
        print(f"Team Size           : {self.team_size} members")
        print(f"Performance Rating  : {self.performance_rating}/5.0")
        print(f"Team Incentive      : ₹{self.team_size * 5000:,.2f}")
        
        # Calculate performance bonus
        if self.performance_rating >= 4.5:
            bonus_pct = 20
        elif self.performance_rating >= 3.5:
            bonus_pct = 15
        elif self.performance_rating >= 2.5:
            bonus_pct = 10
        else:
            bonus_pct = 0
        
        bonus_amount = self.base_salary * (bonus_pct / 100)
        print(f"Performance Bonus   : ₹{bonus_amount:,.2f} ({bonus_pct}%)")
        print(f"Total Salary        : ₹{self.calculate_salary():,.2f}")


# Demo program
if __name__ == "__main__":
    print("="*60)
    print("EMPLOYEE SALARY COMPUTATION SYSTEM")
    print("="*60)
    
    # Create regular employees
    emp1 = Employee("E001", "Amit Verma", 50000)
    emp2 = Employee("E002", "Sneha Patel", 45000)
    
    # Create managers
    mgr1 = Manager("M001", "Vikram Singh", 80000, 8, 4.7)
    mgr2 = Manager("M002", "Anita Desai", 75000, 5, 3.8)
    
    # Display information
    print("\n--- Regular Employees ---")
    emp1.display_info()
    emp2.display_info()
    
    print("\n\n--- Managers (with Incentives) ---")
    mgr1.display_info()
    mgr2.display_info()
    
    print("\n" + "="*60)