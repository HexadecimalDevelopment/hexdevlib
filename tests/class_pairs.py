# class_pairs.py
# A test for hexdevlib grouping
# Used for pairing students in a classroom setting, with the option to assign 2 specific students by adding a space to the end of each student's name

from hexdevlib import Grouping
import random

userinput = None
students = Grouping()
adjustments = []

print("Input the students. To end, use a blank line.")

while userinput != "":
    userinput = input(f"{len(students.roster) + 1}> ")

    if userinput[-1:] == " ":
        if len(adjustments) < 2:
            adjustments.append(userinput[:-1])
            students.add([userinput[:-1]])

    elif userinput != "":
        students.add([userinput])

if len(adjustments) == 2:
    pairs = students.group(2, [adjustments])
else:
    pairs = students.group(2)

random.shuffle(pairs)

print("\nResults:")
for pair in pairs:
    print(" - ".join(pair))