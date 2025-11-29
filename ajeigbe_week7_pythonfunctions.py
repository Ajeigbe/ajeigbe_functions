#week 7 python functions
#this is the updated file for the pull request
# Task 1: Simple Greeting Function

def greet_user():
    print("Welcome to Python programming!")


# Task 2: Function with Parameters

def display_full_name(first_name, last_name):
    print(f"Hello {first_name} {last_name}, nice to meet you!")


# Task 3: Function that Returns a Value

def add_numbers(a, b):
    return a + b


# Task 4: Function That Uses a Global Variable

school_name = "Data Epic Academy"   # global variable

def print_school():
    print(f"I study at {school_name} (global variable).")

    local_message = "This is a local variable inside the function."
    print(local_message)

# CALLING ALL FUNCTIONS
# Task 1
greet_user()

# Task 2
display_full_name("Data", "Epic")

# Task 3
result = add_numbers(10, 5)
print("The sum is:", result)

# Task 4
print_school()

