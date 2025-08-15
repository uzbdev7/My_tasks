class Employee:
    def __init__(self,name:str,employee_id:str,hourly_rate:float = 15.0)->None:
        self.name = name
        self.employee_id = employee_id
        self.hourly_rate = hourly_rate
        self.__working_hours = []

    def log_hours(self,hour:int)->bool:
        if 0 < hour < 24:
         self.__working_hours.append(hour)
         return True
        else:
           return False

    def total_hours(self)->int:
      return sum(self.__working_hours)
    
    def calculate_salary(self)->float:
       return self.total_hours() * self.hourly_rate
    
    def reset_hours(self)->None:
       self.__working_hours.clear()

obj = Employee("Javlon","E101",hourly_rate=10.0) 
print(obj.log_hours(8))    
print(obj.log_hours(10))
print(obj.log_hours(25))
print(obj.log_hours(12))
print(obj.total_hours())
print(obj.calculate_salary())
