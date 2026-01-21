from abc import ABC, abstractmethod


class Person(ABC):
    def __init__(self,name , age , passport , phone):
        self.name = name
        self.age = age 
        self.passport = passport
        self.phone = phone
        
    
    @abstractmethod
    def get_info(self):
        pass
        
        
    @property
    def name (self):
        return self._name
        

    @name.setter
    def name(self, value):
        self._name = value

    @name.deleter
    def name(self):
        del self._name

    @property
    def age (self):
        return self._age

    @age.setter
    def age(self, value):
        if value < 0 :
            ValueError("Xatolik, musbat yosh yozing !")
        self._age = value
        
    @age.deleter
    def age(self):
        del self._age
        
    @property
    def passport(self):
        return self.__passport

    @passport.setter
    def passport(self, value):
        self.__passport = value

    @passport.deleter
    def passport(self):
        del self.__passport
        
    @property
    def phone(self):
        return self.__phone

    @phone.setter
    def phone(self, value):
        self.__phone = value

    @phone.deleter
    def phone(self):
        del self.__phone
        
        
class Employee(Person):
    def __init__(self,name, age, passport, phone, salary):
        super().__init__(name, age, passport, phone)
        self.salary = salary
        
    def get_info(self):
        pass
        

    @property
    def salary(self):
        return self.__salary

    @salary.setter
    def salary(self, value):
        if value < 0:
            raise ValueError("Xatolik, musbat maosh yozing !")
        self.__salary = value

    @salary.deleter
    def salary(self):
        del self.__salary

    def info(self):
        return f"{self.name}, {self.age} yosh, maosh: {self.salary}"

emp1 = Employee("Ali", 25, "AA1234567", "+998901111111", 500)
emp2 = Employee("Vali", 30, "BB7654321", "+998902222222", 800)

print(getattr(emp1, "name"))
print(getattr(emp1, "salary"))

setattr(emp1, "salary", 600)
setattr(emp2, "age", 35)

print(emp1.salary)
print(emp2.age)

delattr(emp1, "salary")

print(hasattr(emp2, "phone"))
print(hasattr(emp2, "salary"))









# *------------------------------------------------------*












from abc import ABC , abstractmethod

class Course(ABC):
    def __init__(self,name,age,pasport,phone):
        self.name = name
        self.age = age
        self.pasport = pasport
        self.phone = phone
        
        
    
    @abstractmethod
    def get_info(self):
        pass
        
        
    @property
    def name (self):
        return self._name
        

    @name.setter
    def name(self, value):
        self._name = value

    @name.deleter
    def name(self):
        del self._name

    @property
    def age (self):
        return self._age

    @age.setter
    def age(self, value):
        if value < 0 :
            ValueError("Xatolik, musbat yosh yozing !")
        self._age = value
        
    @age.deleter
    def age(self):
        del self._age
        
    @property
    def passport(self):
        return self.__passport

    @passport.setter
    def passport(self, value):
        self.__passport = value

    @passport.deleter
    def passport(self):
        del self.__passport
        
    @property
    def phone(self):
        return self.__phone

    @phone.setter
    def phone(self, value):
        self.__phone = value

    @phone.deleter
    def phone(self):
        del self.__phone
        
class OnlineCourse(Course):
    def __init__(self, name, age, pasport, phone):
        super().__init__(name, age, pasport, phone)