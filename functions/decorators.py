# decorators in python 
# note : A decorator in Python is simply a function that wraps around another function to add extra behaviour to it without changing its original code.


## decorator fun
def decorator(func):
    print("Welcome User!")
    func()
    print("Thanks for using us!")

@decorator
def say_hello():
    print("Hello user!")

# we can call decorators multiple times
@decorator
def say_buy():
    print("Bye! user.")


# arguments in the decorator functions

def changes(func):
    def my_inner(x):
        return func(x).upper()
    return my_inner

@changes
def myFunction(nam):
    return " Hello " + nam

print(myFunction("Jhon"))