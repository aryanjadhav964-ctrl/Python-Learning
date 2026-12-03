## **kwargs (short for keyword arguments) allows a Python function to accept an arbitrary number of named arguments that haven't been explicitly defined in the function's signature.

# Inside the function, Python collects all these extra keyword arguments into a standard dictionary (dict), where the argument names are the keys and their values are the dictionary values

# Basic usage Example
################ placing 2 ** [astericks] before the paramerter name by convention, kwargs, though any valid variable name works)
def print_profile(**kwargs):
    print(type(kwargs))
    for key, value in kwargs.items():
        print(f"{key} : {value}")


# "Iterating witout .item() method"
# for key in kwargs:
#     print(f"{key} : {kwargs[key]}")


# calling the fucntion with varying keyword argumnets
# print(print_profile(name = "Aryan", Role = "AI Engineer", city = "Mumbai"))



#### combining *kwargs with other parameters
def create_order(item, quantitiy = 1, *extras, **customer_details):
    print(f"item: {item} (x{quantitiy})")
    print(f"extras: {extras}")
    print(f"customer info : {customer_details}")

# create_order("Masala Chai", 2, "Extra Ginger", "Less Sugar", table = 5, takeaway = False)


####### unpacking the dictionary into function 

def connectdb(host, port, user):
    print(f"Connect to {host}:{port} as {user}")

db_config = {
    "host" : "localhost",
    "port" : 5432,
    "user" : "admin"
}

# unpacking the dictionaries keys and values as a keyword arguments
connectdb(**db_config)
