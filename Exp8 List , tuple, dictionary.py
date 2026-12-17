#experiment 8 : List,tuple,dictionary and functions

import numbers


def display_list(items):
    print("List contents:",items)
def display_tuple(items):
    print("Tuple contents:",items)
def display_dictionary(items):
    print("Dictionary content:",items)
    
#A.list operations
n=int(input("How many integer to insert?"))
position=int(input("Enter position(0-based):"))

if 0<=position<=len(numbers):
    numbers.insert(position, value)
else:
    print("Element not found")
numbers.sort()
