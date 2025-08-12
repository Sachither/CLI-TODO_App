import re

def get_last_todo_number():
    try:
        with open('todo_list.txt', 'r') as file:
            lines = [line.strip() for line in file.readlines() if line.strip()]
        if not lines:
            return 0
        max_number = 0
        for line in lines:
            try:
                # Split on first hyphen only
                number, _ = line.split('-', 1)
                number = int(number.strip())
                if number > max_number:
                    max_number = number
            except (ValueError, IndexError):
                continue  # Skip malformed lines
        return max_number
    except FileNotFoundError:
        return 0

def add_todos():
    while True:
        todo_items = input("Enter your TODO item: (or type 'exit or q' to finish) ").strip()
        if todo_items.lower() in ['exit', 'q']:
            print("Exiting the TODO addition process.")
            break
        if not todo_items:
            print("You must enter a valid TODO item.")
            continue
        regex = re.compile('[@_!#$%^&*()<>?/\|}{~:]')
        if regex.search(todo_items):
            print("TODO item cannot contain special characters.")
            continue
        if len(todo_items) > 100:
            print("TODO item cannot exceed 100 characters.")
            continue
        
        # Read existing items for duplicate check
        try:
            with open('todo_list.txt', 'r') as file:
                lines = [line.strip() for line in file.readlines() if line.strip()]
                existing_items = []
                for line in lines:
                    try:
                        _, description = line.split('-', 1)
                        existing_items.append(description.strip())
                    except (ValueError, IndexError):
                        continue  # Skip malformed lines
                if todo_items in existing_items:
                    print("This TODO item is already in your list.")
                    continue
        except FileNotFoundError:
            existing_items = []

        # Add new item
        try:
            last_number = get_last_todo_number()
            new_number = last_number + 1
            with open('todo_list.txt', 'a') as file:
                file.write(f"{new_number}-{todo_items}\n")
            print(f"TODO item '{todo_items}' added successfully!")
            
            # Display updated list
            with open('todo_list.txt', 'r') as file:
                todo_list = file.read()
                if not todo_list.strip():
                    print("Your TODO list is empty.")
                else:
                    print("Your TODO list:")
                    print(todo_list)
        except FileNotFoundError:
            with open('todo_list.txt', 'w') as file:
                file.write(f"1-{todo_items}\n")
            print(f"TODO item '{todo_items}' added successfully!")
            print("Your TODO list has been created.")
        except Exception as e:
            print(f"An error occurred while adding the TODO item: {e}")

if __name__ == "__main__":
    add_todos()