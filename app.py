import random

# Ask how many people are participating
n = int(input("How many participants? "))

# Create an empty list for the names
names = []

# Ask each participant's name
for i in range(n):
    name = input("Enter a name: ").strip()
    names.append(name)

# Check that there are at least two unique names
if n < 2 or "" in names or len(set(names)) != n:
    print("Please enter at least two different, non-empty names.")

else:
    # Create a copy of the list
    receivers = names.copy()

    # Randomly shuffle the receivers
    random.shuffle(receivers)

    # Check if anyone is assigned to themselves
    valid = False

    while valid == False:
        valid = True

        for i in range(n):
            if names[i] == receivers[i]:
                valid = False

        # Shuffle again if there is a self-match
        if valid == False:
            random.shuffle(receivers)

    # Create an empty dictionary
    assignments = {}

    # Assign each person a receiver
    for i in range(n):
        assignments[names[i]] = receivers[i]

    # Display the final assignments
    print("\nSecret Santa Results:")

    for name in assignments:
        print(name, "→", assignments[name])
