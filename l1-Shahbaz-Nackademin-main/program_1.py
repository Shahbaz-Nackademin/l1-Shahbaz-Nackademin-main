# Create a program that generates a list of 100 random numbers.
# Try to handle errors by using if-statements or try-except blocks.
# You can Google how this can be done.
# Show a menu for the user that gives the following choices:

# 1. Show all data in the list (NOTE: YOU SHOULD NOT JUST PRINT THE ENTIRE LIST, e.g., print(my_list) is wrong)
# 2. Sort the list in ascending order
# 3. Sort the list in descending order
# 4. Add a number
# 5. Remove a specific number
# 6. Remove the last number
# 7. Remove the first number
# 8. Sum all numbers

# You should try to use separate functions for each functionality.

# Starting code
import random

print("DEBUG: SCRIPT STARTED")

random_numbers = []
for _ in range(100):                             # Genereated 100 random numbers between 1-95.
    random_numbers.append(random.randint(1, 95))

print("DEBUG: numbers created =", len(random_numbers), "first5 =", random_numbers[:5])    # Debug print because i was stuck for a while and did not know why my data was not showing but i fixed it later.

def show_data():
    print("DEBUG: show_data() CALLED")
    for i, number in enumerate(random_numbers, start=1):
        print(f"{i}: {number}")

# menu

def sort_ascending():           # Sorts the list in ascending 
    random_numbers.sort()
    print("sorted ascending.")
 
def sort_descending():         # Sorts the list in descending
    random_numbers.sort(reverse=True)
    print("sorted descending.")

# Add more functions below

def add_number():             # Adds a number to the list
    try:
        num = int(input("enter a number:"))
        random_numbers.append(num)
        print(f"{num} added.")
    except ValueError:
        print("input invalid. Please enter an integer.")


def remove_number():         # Removes a specific number from the list like 5 
    try:
        num = int(input("enter a number to remove: "))
    except ValueError:
        print("please enter a valid integer.")
        return

    if num in random_numbers:
        random_numbers.remove(num)
        print(f"{num} removed.")
    else:
        print(f"{num} not found in list.")

    
def remove_last():            # Removes the last number in the list
    if random_numbers:
        print("removed last number:", random_numbers.pop())
    else:
        print("list is nonnnnn existent.")


def remove_first():           # Removes the first number in the list
    if random_numbers:
        print("removed first number:", random_numbers.pop(0))
    else:
        print("list is noooooooonnnnn existentttt")

def sum_numbers():            # Sums all the numbers in the list
    print("sum of numbers:", sum(random_numbers))


# Logic for your menu
while True: 
    try:    
        user_choice = int(input(
""" 
    1. Show all data in the list
    2. Sort the list in ascending order
    3. Sort the list in descending order
    4. Add a number
    5. Remove a specific number
    6. Remove the last number
    7. Remove the first number
    8. Sum all numbers 
    9. quit
    choose: """
            ).strip())  # Had a big problem with extra spaces causing ValueError so i added .strip() to remove them.
    except ValueError:
        print("please enter a number from 1-9.")
        continue

    if user_choice == 1:
        show_data()
        
    elif user_choice == 2:
        sort_ascending()
        
    elif user_choice == 3:
        sort_descending()
        
    elif user_choice == 4:
        add_number()
        
    elif user_choice == 5:
        remove_number()
        
    elif user_choice == 6:
        remove_last()
        
    elif user_choice == 7:
        remove_first()
        
    elif user_choice == 8:
        sum_numbers()
    
    elif user_choice == 9:
        print("Bye Bye!")
        break                # wanted to add this was more troublesome than i thought because i was stuck when it came to showing all data because i was writing the code in a nother file in python_coding.py.
                             # I had to ask chat for help to firgure out whhy my data was not showing and it was because of the file it was powershell errors not python so i went around in a circle trying to figure it out lol.