## all about the functions ##

## defining and calling the fucntions ##
def greet():
    print("Namaste! Welcome to python")

# greet() ## calling the function 

## parameters aand arguments
## def "function name" ("parameters")
def calculate_gst(amount, rate):
    return amount + (amount * rate / 100)

## variableName = funName(argument) While calling the function 
gst = calculate_gst(1000, 18) 
# print(" Your bill + gst = ", gst)

## argument types 

## number of arguments : nums of argument must be same to nums of parameters 
def my_function(fname, lname):
    print(f" hello {fname} {lname}")

# my_function("Aryan", "Jadhav")
# my_function(fname = "Aryan", lname = "Jadhav")
# my_function(fname = "Aryan")        ### this line will give error
# my_function("Aryan", "Jadhav", "IT Student")   ## this line will give error

# my_function("Jadhav", "Aryan") ## fanme becomes lastname and last name becomes first name
## note : The order of argument matters (for defualt and positional arguments) 


##### defualt parameters

def name(name = "Jhon"):
    print(f"hello {name}")

# name() ## this returns hello Jhon


#### keyword argument 

## we can send argument with " key = value" syntax
def animal(animal, name):
    print(f"I have pet {animal}")
    print(f"Name is {name}")

# animal(name = "Malhar", animal= "Dog")

## note : "The order of argument is not matters" in keyword argument 


## note :
# We can pass different data types as an argumnet and also get different data type in return

# Positional-only argument and Keyword only argument
# positional only argumnet : 
# written using ", /"
# the argument before the ", /" is positional-only argumnet

# Keyword only argument :
# written usin " * "
# the argumnets after " * " is keword-only argument 

# above positional only and keword only args as well as positional and keyword only parameters

# we can mix them, We can combine position only and key word only args  
