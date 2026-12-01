
logged_names = []

while True:
    name = input(str("Enter a name: "))
    if name.lower() == "stop":
        break

    if not name.endswith("."):
        print("Missing a period!")
        continue

    if not name[0].isupper():
        print("Must start with a capital letter!")
        continue
        
    if " " in name:
        print("Only one word allowed!")
        continue

    if len(name) < 3:
        print("Name must be at least 3 characters!")
        continue
    
    logged_names.append(name)
    print("")

print("Valid names: ")
for logged_name in logged_names:
    print(f"{logged_name} is {len(logged_name)} characters")
    
