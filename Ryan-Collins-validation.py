
logged_names = []


# Starts the program, prompting the user to enter a name, and if stop is used, it ends the program
while True:
    name = input(str("Enter a name: "))
    if name.lower() == "stop":
        break

# Sees if the name ends with a period
    if not name.endswith("."):
        print("Missing a period!")
        continue

# Sees if the name is uppercase
    if not name[0].isupper():
        print("Must start with a capital letter!")
        continue

# checks if space is in the name
    if " " in name:
        print("Only one word allowed!")
        continue

# checks the length of the name
    if len(name) < 3:
        print("Name must be at least 3 characters!")
        continue

# logs the names and appends them to the list
    logged_names.append(name)
    print("")

# prints the names
print("Valid names: ")
for logged_name in logged_names:
    print(f"{logged_name} is {len(logged_name)} characters")
    
