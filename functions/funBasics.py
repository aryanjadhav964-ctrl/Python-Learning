## all about the functions ##

## defining and calling the fucntions ##
def greet():
    print("Namaste! Welcome to python")

greet() ## calling the function 

## parameters aand arguments
## def "function name" ("parameters")
def calculate_gst(amount, rate):
    return amount + (amount * rate / 100)

## variableName = funName(argument) While calling the function 
gst = calculate_gst(1000, 18) 
print(" Your bill + gst = ", gst)