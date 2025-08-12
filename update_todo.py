import re
def update_todo_item(todo_number, new_todo):
    try:
        with open('todo_list.txt', 'r') as file:
            lines = file.readlines()

        found = False
        updated_lines = []
        regex = re.compile('[@_!#$%^&*()<>?/\|}{~:]')
        for line in lines:
            line = line.strip()
            if line:
                line_number = line.split('-')[0].strip()
                if line_number == todo_number:
                    found = True
                    # new_todo = input(f"Enter the updated TODO item for '{line}': ").strip()
                    updated_lines.append(f"{line_number}-{new_todo}")
                else:
                    updated_lines.append(line)
                    
        if not found:
            print(f"TODO item '{todo_number}' not found.")
            return
        if regex.search(new_todo):
            print("TODO item cannot contain special characters.")
            return
        if len(new_todo) > 100:
            print("TODO item cannot exceed 100 characters.")
            return

        with open('todo_list.txt', 'w') as file:
            for line in updated_lines:
                file.write(line + "\n")

        print(f"TODO item '{todo_number}' has been updated successfully!")
        with open('todo_list.txt', 'r') as file:
            print(file.read())
    except FileNotFoundError:
        print("The TODO list file does not exist. Please create a TODO item first.")

if __name__ == "__main__":
    todo_to_update = input("Enter the TODO item number you want to update: ").strip()
    new_todo = input("Enter the new TODO item description: ").strip()
    update_todo_item(todo_to_update, new_todo)