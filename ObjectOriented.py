from abc import ABC, abstractmethod

# class File(object):
#     file_object = None
#     def __init__(self, b):
#         if b:
#             self.file_object = "something"

# f = File()
# if not f.file_object:
#     print("No file Object")

class Spot(ABC):
    
    total_available_spot = 0 
    def __init__(self):
        print("This is an abstact class __init__")

    def addSpot(self):
        print("I am in add()")
        self.addSomeSpot()

    @abstractmethod
    def printSomething(self):
        print(f"This is printSomething from Abstract Class {self.total_available_spot}")
        pass 

class HandicappedSpot(Spot):
    def __init__(self, total_spots):
        self.total_spots = total_spots
        print("This is a HandicappedSpot __init__")

    def printSomething(self):
        return super().printSomething()

    def addSomeSpot(self):
        self.total_spots += 1 
        print(f"In addSomeSpot {self.total_spots}")

class SmallCarSpot(Spot):
    def __init__(self, total_spots):
        self.total_spots = total_spots
        print("This is a HandicappedSpot __init__")

    def printSomething(self):
        return super().printSomething()

    def addSpot(self):
        self.total_spots += 1 
        print(f"In Small car addSomeSpot {self.total_spots}")


# print(Spot.getTotalSpots())
hd = HandicappedSpot(100)
hd.printSomething()
hd.addSpot()

sc = SmallCarSpot(50)
sc.addSpot()

class AnAbstractBaseClass(ABC):
    def __init__(self, val):
        self.val = val
        print("This is an Abstract Base class __init__")
    
    @staticmethod
    def parseline():
        return "abc"

    @abstractmethod
    def printSomething(self):
        pass
    
    @abstractmethod
    def printNothing(self):
        pass

class AConcereteClass(AnAbstractBaseClass):
    def printSomething(self):
        print(f"This is an concrete class printing Something {self.val}")
        pass
    
    def printNothing(self):
        pass

class BConcreteClass(AnAbstractBaseClass):
    def printSomething(self):
        pass

    def printNothing(self):
        print("This is a method on concrete class to print Nothing")
        pass

# obj = AnAbstractBaseClass(10)
print(AnAbstractBaseClass.parseline())
obj = AConcereteClass(10)
obj.printSomething()

obj2 = BConcreteClass(20)
obj2.printNothing()

class Car:
    def __init__(self, name, make, mileage):
        self._name = name
        self.__make = make
        self.mileage = mileage
        print("This is an  Base class __init__")

    def description(self):
        return f"The {self._name} {self.__make} car gives mileage of {self.mileage}"

class BMW(Car):
    def __init__(self, name, make, mileage):
        super().__init__(name, make, mileage)
        print("This is derived class __init__")

    # def description(self):
    #     return f"This is {self.name} {self.make} description {self.mileage}"
     

class Audi(Car):
    def description(self):
        return f"This is Audis description" 

    def audi_desc(self):
        return f"This is audi_desc"

# regular class and object description 
honda = Car("Honda", "Accord", "15")
print(honda.description())

# Encapsulation
print(honda._name)
# print(honda.__make)
print(honda._Car__make) #name mangling


# Inheritance
bmw = BMW("BMW", "Serie5", 10)
print(bmw.description())

audi = Audi("Audi","Q4", 16)
print(audi.audi_desc())
print(audi.description())

# Polymorphism
# when one function has more than one implementation on subclasses

car = Car("someCar", "model1", "15")
bmw = BMW("BMW", "model2", "15")
audi = Audi("Audi", "asda", "15")

for obj in (car, bmw, audi):
    print(obj.description())




class a(object):
    def __init__(self, line):
        self.line = line
        print("a")
        pass 
    
    @abstractmethod
    def absmethod(self):
        print("a's abs method")
        pass


class b(a):
    def __init__(self):
        print("b")
    
    def absmethod(self):
        print("b's absmethod")

# aa = a()
# aa.absmethod()
# bb = b()
# bb.absmethod()


import sqlite3

connection = sqlite3.connect("aquarium.db")
print(connection.total_changes)

cursor = connection.cursor()
# cursor.execute("CREATE TABLE fish (name TEXT, species TEXT, tank_number INTEGER)")
# cursor.execute("INSERT INTO fish VALUES ('Sammy', 'shark', 1)")
# cursor.execute("INSERT INTO fish VALUES ('Jamie', 'cuttlefish', 7)")
rows = cursor.execute("SELECT name, species, tank_number FROM fish").fetchall()
print(rows)

import gc

class someObj:
    def __init__(self):
        print("The object is created")
    
    def __del__(self):
        print("The Object is deleted")

var1 = someObj()
var2 = var1
var3 = var2 

var3 = None 
print("var3 is set to None")

var2 = None 
print("var2 is set to None")

print("var1 is set to None")
var1 = None 

for i in range(10):
    dic = {}
    dic[0] = dic

print("Collecting")
n = gc.collect()
print(f"Collected {n} objects")

class Student:
    def __init__(self, fname, lname):
        self.fname = fname
        self.lname = lname
    
    @property
    def fullname(self):
        return self.fname +' '+ self.lname

	# generate email using first and last name
    def email(self):
        return '{}.{}@studytonight.com'.format(self.fname, self.lname)

# student s1
s1 = Student('Tony', 'Stark')
print('Fullname of s1 is ', s1.fullname)
print('And email address = ', s1.email())

# now updating the s1 object's first name
s1.fname = 'Steve'
print('Fullname of s1 is ', s1.fullname)
print('And email address = ', s1.email())