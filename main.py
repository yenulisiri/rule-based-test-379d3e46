class Todo:
    def __init__(self, title: str="", done: bool=False):
        self.title = title
        self.done = done
    def __init__(self, title: str):
        if not title or title.isspace():
            raise ValueError("Todo title cannot be empty.")
        self.title = title
        self.done = False
    def toggle(self) -> None:
        self.done = not self.done
    def isDone(self) -> bool:
        return self.done
    def getTitle(self) -> str:
        return self.title
    def __str__(self) -> str:
        status = "\u2713" if self.done else "\u25cb"
        return f"[{status}] {self.title}"

class TodoApp:
    def __init__(self, manager: TodoManager=None):
        self.manager = manager
    def __init__(self):
        self.manager = TodoManager()
    def start(self) -> None:
        print("Welcome to Simple Todo List!")
        running = True
        while running:
            self.showMenu()
            choice = self.getInput("Enter your choice: ")
            running = self.handleUserChoice(choice)
    def showMenu(self) -> None:
        print("\n--- Menu ---")
        print("1. Add Todo")
        print("2. View Todos")
        print("3. Toggle Todo Status")
        print("4. Remove Todo")
        print("5. Exit")
        print(f"Current todos: {self.manager.getTodoCount()}")
    def getInput(self, prompt: str) -> str:
        return input(prompt).strip()
    def getIntInput(self, prompt: str) -> int:
        while True:
            try:
                value = input(prompt).strip()
                return int(value)
            except ValueError:
                print("Invalid input. Please enter a number.")
    def displayTodos(self) -> None:
        todos = self.manager.getAllTodos()
        if not todos:
            print("No todos found!")
            return
        print("\n--- Your Todos ---")
        for i, todo in enumerate(todos):
            print(f"{i + 1}. {todo}")
    def handleUserChoice(self, choice: str) -> bool:
        if choice == '1':
            title = self.getInput("Enter todo title: ")
            self.manager.addTodo(title)
        elif choice == '2':
            self.displayTodos()
        elif choice == '3':
            self.displayTodos()
            if self.manager.getTodoCount() > 0:
                index = self.getIntInput("Enter todo number to toggle: ") - 1
                self.manager.toggleTodo(index)
        elif choice == '4':
            self.displayTodos()
            if self.manager.getTodoCount() > 0:
                index = self.getIntInput("Enter todo number to remove: ") - 1
                self.manager.removeTodo(index)
        elif choice == '5':
            print("Exiting application. Goodbye!")
            return False
        else:
            print("Invalid choice. Please try again.")
        return True

class TodoManager:
    def __init__(self, todos: list[Todo]=None, todo : manages=None):
        self.todos = todos
        self.todo : manages = todo : manages
    def __init__(self):
        self.todos = []
    def addTodo(self, title: str) -> None:
        try:
            todo = Todo(title)
            self.todos.append(todo)
            print(f"Todo '{title}' added successfully!")
        except ValueError as e:
            print(f"Error: {e}")
    def removeTodo(self, index: int) -> None:
        if 0 <= index < len(self.todos):
            removed_todo = self.todos.pop(index)
            print(f"Todo '{removed_todo.getTitle()}' removed.")
        else:
            print("Invalid todo index.")
    def toggleTodo(self, index: int) -> None:
        if 0 <= index < len(self.todos):
            todo = self.todos[index]
            todo.toggle()
            status = "done" if todo.isDone() else "pending"
            print(f"Todo '{todo.getTitle()}' marked as {status}.")
        else:
            print("Invalid todo index.")
    def getAllTodos(self) -> list[Todo]:
        return self.todos
    def getPendingTodos(self) -> list[Todo]:
        return [todo for todo in self.todos if not todo.isDone()]
    def getTodoCount(self) -> int:
        return len(self.todos)

if __name__ == "__main__":
    todo_manager = TodoManager()
    try:
        todo_app = TodoApp(todo_manager)
    except TypeError:
        todo_app = TodoApp()
    if hasattr(todo_app, 'manager') and getattr(todo_app, 'manager', None) is None:
        setattr(todo_app, 'manager', todo_manager)
    if hasattr(todo_app, 'start') and callable(getattr(todo_app, 'start')):
        todo_app.start()

