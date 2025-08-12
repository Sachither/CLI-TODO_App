
def delete_todo(todo_number):
    try:
        with open('todo_list.txt', 'r') as file:
            lines = file.readlines()

        found = False
        filtered_lines = []
        for line in lines:
            line = line.strip()
            if line:
                line_number = line.split('-')[0].strip()
                if line_number == todo_number:
                    found = True
                else:
                    filtered_lines.append(line)
        if not found:
            print(f"TODO item '{todo_number}' not found.")
            return
        with open('todo_list.txt', 'w') as file:
            for i, line in enumerate(filtered_lines, 1):
                description = line.split('-', 1)[1]
                file.write(f"{i}-{description}\n")

        print(f"TODO item '{todo_number}' has been deleted successfully!")
        with open('todo_list.txt', 'r') as file:
                print(file.read())
                
    except FileNotFoundError:
        print("The TODO list file does not exist. Please create a TODO item first.")

if __name__ == "__main__":
    todo_to_delete = input("Enter the TODO item number you want to delete: ").strip()
    delete_todo(todo_to_delete)