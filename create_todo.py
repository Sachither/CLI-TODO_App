import re

def create_todos():
    todo_list = []
    try:
        with open('todo_list.txt', 'r') as file:
            lines = [line.strip() for line in file.readlines() if line.strip()]
            todo_list = [line.split('-')[1] for line in lines]  # Existing descriptions
            last_number = int(lines[-1].split('-')[0]) if lines else 0
    except FileNotFoundError:
        last_number = 0
    while True:
        todo_items = input("Enter your TODO item: (or type 'exit or q' to finish) ").strip()
        regex = re.compile('[@_!#$%^&*()<>?/\|}{~:]')
        if todo_items.lower() in ['exit', 'q']:
            break
        elif not todo_items:
            print("You must enter a valid TODO item.")
            continue
        if regex.search(todo_items):
            print("TODO item cannot contain special characters.")
            continue
        if todo_items in todo_list:
            print("This TODO item is already in your list.")
            continue
        if len(todo_items) > 100:
            print("TODO item cannot exceed 100 characters.")
            continue
        todo_list.append(todo_items)
        last_number += 1
        with open('todo_list.txt', 'a') as file:
            file.write(f"{last_number}-{todo_items}\n")
        print(f"TODO item '{todo_items}' added successfully!")
    if not todo_list:
        print("No new TODO items were added.")
    else:
        print("Your TODO list:")
        with open('todo_list.txt', 'r') as file:
            print(file.read())
            
if __name__ == "__main__":
    create_todos()