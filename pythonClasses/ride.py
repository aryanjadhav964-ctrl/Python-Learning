### creating class and its objects

class myclass:
    x =5
    # print("Hello my class")

# myObject = myclass()
# print(myObject.x) # accesing the class properties

## we can create multiple objects of same class
p1 = myclass()
p2 = myclass()
p3 = myclass()
del p3
# print(p3.x)



## __init__() 
####  Without the __init__() method, you would need to set properties manually for each object:
# What you write:
# p1.greet()
# What Python actually executes behind the scenes:
# Person.greet(p1)
######### for example ##########
## class without init block 

class Person:
    pass

p1 = Person()
p1.name = "John"
p1.age = 20

## we should write it again and again for similar each new one

##### class using init ####

class NewPerson:
    def __init__(self, name, age, city = "Mumbai"):
        self.name = name
        self.age = age
        self.city = city

p1 = NewPerson("John", 21, "Satara")
p2 = NewPerson("Raj", 22)

# print(f"{p2.name} and age is {p2.age} living in {p2.city}")
# print(p1.name)
# print(p1.age)
# print(p1.city)

## note : we can assign defualt values in __inti__ method
##      : we can add multiple parameters
##      : Self does not have named to be self [ Example in DemoPerson class]

class DemoPerson:
    def __init__(myObj, name, year):
        myObj.name = name
        myObj.year = year

    def greet(abc):
        print(f"Hello, my name is {abc.name}")

p1 = DemoPerson("Onkar", 2007)
# print(f"name is {p1.name} and year is {p1.year}")
# p1.greet()


### accessing properties with self

class Car:
    def __init__(self, brand, model, year):
        self.brand = brand
        self.model = model
        self.year = year

    def display_info(self):
        print(f"{self.year} {self.brand} {self.model}")

car1 = Car("BMW", "M5", 2025)
# car1.display_info()


###### calling methods with self ######

# You can also call other methods within the class using self:
class Person2():
    
    def __init__(self, name):
        self.name = name

    def greet(self):
        return "Hello, " + self.name

    def welcome(self):
        message = self.greet()
        print(message + "! Welcome to our website.")

p1 = Person2("Tobias")
p1.welcome()