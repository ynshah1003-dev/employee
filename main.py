# Create an abstract class Employee with the abstract method calculate_salary().
# Make FullTime (salary = basic + allowance) and PartTime (salary = hours × rate), using super() in the constructors. (3)
# Overload > for FullTime. (1)
# Store 4 employees in a list, convert their salaries to a NumPy array, and find the average. (2)
# Print the names (in capitals) of employees earning above average, using np.where. (1)
# Show that an abstract class cannot be instantiated, using try/except. (1)
# Draw a pie chart of the salaries. (1)

from abc import ABC, abstractmethod
import numpy as np
inport matplotlib.pyplot as plt
class Employee(ABC):
  def __init__(self,name):
    self.name = name
  @abstractmethod
  def calculate_salary(self):
    pass

class FullTime(Employee):
  def __init__(self,name,basic,allowance):
    super().__init__(name)
    self.basic = basic
    self.allowance = allowance
  def calculate_salary(self):
    return self.basic + self.allowance
  def __gt__(self,other):
    return self.calculate_salary > other,calculate.salary

class PartTime(Employee):
  def __init__(self,name,hours,rate):
    super().__init__(name)
    self.hours = hours
    self.rate = rate
  def calculate_salary(self):
    return self.hours * self.rate

emps = [FullTime("Amit", 30000, 5000),
        PartTime("Neha", 80, 200),
        FullTime("Kiran", 25000, 4000),
        PartTime("Raj", 120, 250)]

salaries = np.array([e.calculate_salary() for e in emps])
avg = salaries.mean()
print("Salaries: ",salaries)
print("average: ", avg)

above = np.where(salaries > avg)[0]
for i in above:
  print(emp[i].name.upper()," earns above average")

print("Amit > Kiran", emp[0] > emp[2])

try:
  e = Employee("Test")
except TypeError:
  print("Cannot create object of abstract class")

labels = [e.name for e in emps]
plt.pie(salaries, labels=labels, autopct=%1.1f%%)
plt.title("Salary Share")
plt.show()
