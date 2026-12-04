# File: exam2_review_session_sol.py

# Practice Problem 1: Sort Files 

def sort_files():
    for file in kathi:
        if file == school:
            if file == homework:
                mv file /homework/file
            elif file == notes:
                mv file /notes/file
            else:
                mv file /misc/file
        else:
            None
    return print("Files successfully sorted!")

# Practice Problem 2: Covid Lecture

# There are lots of ways to solve this problem, that's the beauty of coding! This is one way to do it.

import time

i = 60 # seconds for this example, but if you wanted to run this for an hour you can change to minutes 
def participation():
    while i > 0:
        time.sleep(1) # in seconds
        if i % 10 == 0: # recall mod returns the remainder of division, floor returns the number of times a number is divisible by
            print("I'm confused, can you explain that again?")
        elif i % 12 == 0:
            print("Thank you, that makes more sense!")
        i -= 1 # can make this run faster if you increase i
    return print("Class over! Participation granted successfully." )


# Problem 3: Day in SF

public_transit = {“bart”: [42, 35, 32, 32, 45, 68, 78], 
                “bus”: [70, 61, 54, 52, 50, 71, 80],
                “uber”: [60, 40, 28, 36, 49, 82, 66]
                }

def travel_time():
    a = min(public_transit.values())
    for key in public_transit:
        for value in key:
            if value == a:
                min_transit_type = key
                time_index = a.index()
                if time_index == 0:
                    time_index = 12
            else:
                None
    return print(f"The fastest type of transit to get to SF is {key} at {time_index} pm.")

# Problem 4: Good Morning, Mars!

# Live code this one! 

