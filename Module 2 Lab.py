"""Kenneth McIntire, Module 2 Lab.py, takes name input and GPA input and checks to see if the student has made the honor roll or dean's list"""
last_name = ""
GPA = 0.0
while last_name != "ZZZ":
    last_name = input("Enter student last name (enter ZZZ to exit): ")
    GPA = input("Enter student GPA: ")
    if GPA > 3.5:
        print(last_name + " has made the Dean's list")
    elif GPA > 3.25:
        print(last_name + " has made the Honor Roll")