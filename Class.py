class Employee:
    def __init__(self, name: str, employee_id: str, soatlik: float = 15.0) -> None:
        self.name = name
        self.employee_id = employee_id
        self.ishlagan_soati = []  
        self.soatlik = soatlik  

    def log_hours(self, hour: int) -> bool:
        if 0 <= hour <= 24:
            self.ishlagan_soati.append(hour)
            return True
        else:
            return False 

    def total_hours(self) -> int:
        return sum(self.ishlagan_soati)

    def calculate_salary(self) -> float:
        return self.total_hours() * self.soatlik

    def reset_hours(self) -> None:
        self.ishlagan_soati.clear()

xodim = Employee("Axrorbek", "A101", soatlik=20.0)

print(xodim.log_hours(8))   
print(xodim.log_hours(9))     
print(xodim.log_hours(15))    
print(xodim.log_hours(25))   

print(xodim.total_hours())        
print(xodim.calculate_salary())   

xodim.reset_hours()
print(xodim.total_hours())        
print(xodim.calculate_salary())    


