## python *args [ arbitory Argumnet ]

# *args = we pass argumnet in the function and it turns into tuple / becomes a tuple for that function

## normally 

def add(a, b):
    return a + b

print(add(1,3))
## but what if I add more than 2 nums it will gives error
# print(add(1,2,3)) ## the error : add() takes 2 possitional arguments but 3 were given

# to solve above error the trick is : we use *args [ arbitory arguments ]
def add(*args):
    total = 0
    for num in args:
        total += num
    return total
print(f"Total : {add(1,2,3,4)}") 

# def add(*args) : in above fun we can use different name instade of *args as a parameter of the function 


## practice problems
## multiplier
#  
def multiply_all(*nums):
    total_mutltiplication = 1
    if type(nums) == tuple:
        for num in nums:
            total_mutltiplication *= num
    elif nums == None:
        return -1
    return total_mutltiplication

print(f"The multiplication {multiply_all(10, 20, 33, 2)}")


## filter by data type
str_data = []
int_data = []
tup_data = []
list_data = []
dict_data = []
set_data = []

def filter_data(*data):
    for element in data:
        if type(element) == str:
            str_data.append(element)
        elif type(element) == int:
            int_data.append(element)
        elif type(element) == tuple:
            tup_data.append(element)
        elif type(element) == list:
            list_data.append(element)
        elif type(element) == dict:
            dict_data.append(element)
        elif type(element) == set:
            set_data.append(element)
    return "data is sorted"


def testing_filter_method():
    filter_data("Hey", "I am", "Aryan",
             21, 100, 
             (99, "aa", "bb",), 
             ["I am list mem 1", "I am list mem 2"], 
             {"name" : "Aryan", "age" : 20, "Subject": "IT"},
              {10, 20, 30} )

    print(f"This is the string {str_data}")
    print(f"This is the int {int_data}")
    print(f"This is the tuple {tup_data}")
    print(f"This is the list {list_data}")
    print(f"This is the dictionary {dict_data}")
    print(f"This is the set {set_data}")

# testing_filter_method()


# 3rd and 4th - ("Custome string joiner" and "Second largest number") remaining  

## 4th : The second largest number

def second_largest(*args):

    if len(args) < 2:
        return None

    largest = float('-inf')
    secondLargest = float('-inf')

    for num in args:
        if num > largest:
            secondLargest = largest
            largest = num
        elif secondLargest < num and largest != num:
            secondLargest = num

    if secondLargest == float('-inf'):
        return None

    return secondLargest

print(f"Second largest number is : {second_largest(1,22,88, 23, 0, 90, 99)}")