from create_todo import create_todos
from delete_todo import delete_todo
from update_todo import update_todo_item
from add_todo import add_todos

print("Welcome, what will you like to add to your TODO list?")

user_intent = input("""Type 'create or 1' to add a TODO item,
                Type 'delete or 2' to delete, 
                Type 'view or 3' to view your TODO list,
                Type 'update or 4' to update a TODO item,
                Type 'add or 5' to add a new TODO item,
                Type 'clear or 6' to clear your TODO list,
                or 'exit or 7' to quit: """).strip().lower()

if user_intent in ['exit', 'quit', '7']:
    print("Exiting the TODO application. Goodbye!")
elif user_intent in ['create', '1']:
    create_todos()
elif user_intent in ['delete', '2']:
    todo_to_delete = input("Enter the TODO item number you want to delete: ").strip()
    delete_todo(todo_to_delete)
elif user_intent in ['view', '3']:
    with open('todo_list.txt', 'r') as file:
        todo_list = file.read()
        if not todo_list.strip():
            print("Your TODO list is empty.")
        else:  
            print("Your TODO list:")
            print(todo_list)
elif user_intent in ['update', '4']:
    todo_to_update = input("Enter the TODO item number you want to update: ").strip()
    new_todo = input("Enter the new TODO item description: ").strip()
    update_todo_item(todo_to_update, new_todo)

elif user_intent in ['add', '5']:
    add_todos()
    
elif user_intent in ['clear', '6']:
    with open('todo_list.txt', 'w') as file:
        file.write("")
    print("TODO list cleared successfully!")