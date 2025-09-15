import unittest
from unittest.mock import patch, call
from io import StringIO
from main import Todo, TodoApp, TodoManager

class TestTodo(unittest.TestCase):

    def test_todo_creation_with_title(self):
        todo = Todo("Buy groceries")
        self.assertEqual(todo.getTitle(), "Buy groceries")
        self.assertFalse(todo.isDone())

    def test_todo_creation_empty_title_raises_value_error(self):
        with self.assertRaises(ValueError) as context:
            Todo("")
        self.assertEqual(str(context.exception), "Todo title cannot be empty.")

    def test_todo_creation_whitespace_title_raises_value_error(self):
        with self.assertRaises(ValueError) as context:
            Todo("   ")
        self.assertEqual(str(context.exception), "Todo title cannot be empty.")

    def test_todo_toggle(self):
        todo = Todo("Pay bills")
        todo.toggle()
        self.assertTrue(todo.isDone())
        todo.toggle()
        self.assertFalse(todo.isDone())

    def test_todo_is_done(self):
        todo = Todo("Walk the dog")
        self.assertFalse(todo.isDone())
        todo.done = True
        self.assertTrue(todo.isDone())

    def test_todo_get_title(self):
        todo = Todo("Do laundry")
        self.assertEqual(todo.getTitle(), "Do laundry")

    def test_todo_str_representation_pending(self):
        todo = Todo("Read a book")
        self.assertEqual(str(todo), "[] Read a book")

    def test_todo_str_representation_done(self):
        todo = Todo("Learn Python")
        todo.done = True
        self.assertEqual(str(todo), "[] Learn Python")


class TestTodoManager(unittest.TestCase):

    def setUp(self):
        self.manager = TodoManager()

    def test_add_todo(self):
        self.manager.addTodo("Write unit tests")
        self.assertEqual(self.manager.getTodoCount(), 1)
        self.assertEqual(self.manager.getAllTodos()[0].getTitle(), "Write unit tests")

    @patch('sys.stdout', new_callable=StringIO)
    def test_add_todo_empty_title(self, stdout):
        self.manager.addTodo("")
        self.assertEqual(self.manager.getTodoCount(), 0)
        self.assertIn("Error: Todo title cannot be empty.", stdout.getvalue())

    def test_remove_todo(self):
        self.manager.addTodo("Clean the house")
        self.manager.removeTodo(0)
        self.assertEqual(self.manager.getTodoCount(), 0)

    @patch('sys.stdout', new_callable=StringIO)
    def test_remove_todo_invalid_index(self, stdout):
        self.manager.addTodo("Go to the gym")
        self.manager.removeTodo(1)
        self.assertIn("Invalid todo index.", stdout.getvalue())
        self.assertEqual(self.manager.getTodoCount(), 1)

    def test_toggle_todo(self):
        self.manager.addTodo("Call a friend")
        self.manager.toggleTodo(0)
        self.assertTrue(self.manager.getAllTodos()[0].isDone())
        self.manager.toggleTodo(0)
        self.assertFalse(self.manager.getAllTodos()[0].isDone())

    @patch('sys.stdout', new_callable=StringIO)
    def test_toggle_todo_invalid_index(self, stdout):
        self.manager.addTodo("Fix the car")
        self.manager.toggleTodo(1)
        self.assertIn("Invalid todo index.", stdout.getvalue())

    def test_get_all_todos(self):
        self.manager.addTodo("Buy a gift")
        self.manager.addTodo("Wrap the gift")
        todos = self.manager.getAllTodos()
        self.assertEqual(len(todos), 2)
        self.assertEqual(todos[0].getTitle(), "Buy a gift")
        self.assertEqual(todos[1].getTitle(), "Wrap the gift")

    def test_get_pending_todos(self):
        self.manager.addTodo("Pack for vacation")
        self.manager.addTodo("Water plants")
        self.manager.toggleTodo(0)
        pending_todos = self.manager.getPendingTodos()
        self.assertEqual(len(pending_todos), 1)
        self.assertEqual(pending_todos[0].getTitle(), "Water plants")

    def test_get_todo_count(self):
        self.assertEqual(self.manager.getTodoCount(), 0)
        self.manager.addTodo("Renew driver's license")
        self.assertEqual(self.manager.getTodoCount(), 1)

class TestTodoApp(unittest.TestCase):
    def setUp(self):
        self.manager = TodoManager()
        self.app = TodoApp(self.manager)

    @patch('sys.stdout', new_callable=StringIO)
    @patch('builtins.input', side_effect=['1', 'Task 1', '5'])
    def test_add_todo_through_app(self, mock_input, mock_stdout):
        self.app.start()
        self.assertEqual(self.manager.getTodoCount(), 1)
        self.assertEqual(self.manager.getAllTodos()[0].getTitle(), "Task 1")
        self.assertIn("Todo 'Task 1' added successfully!", mock_stdout.getvalue())
        self.assertIn("Exiting application. Goodbye!", mock_stdout.getvalue())

    @patch('sys.stdout', new_callable=StringIO)
    @patch('builtins.input', side_effect=['2', '5'])
    def test_view_todos_empty(self, mock_input, mock_stdout):
        self.app.start()
        self.assertIn("No todos found!", mock_stdout.getvalue())
        self.assertIn("Exiting application. Goodbye!", mock_stdout.getvalue())

    @patch('sys.stdout', new_callable=StringIO)
    @patch('builtins.input', side_effect=['1', 'Task 1', '2', '5'])
    def test_view_todos_non_empty(self, mock_input, mock_stdout):
        self.app.start()
        self.assertIn("[] Task 1", mock_stdout.getvalue())
        self.assertIn("Exiting application. Goodbye!", mock_stdout.getvalue())

    @patch('sys.stdout', new_callable=StringIO)
    @patch('builtins.input', side_effect=['1', 'Task 1', '3', '1', '5'])
    def test_toggle_todo_through_app(self, mock_input, mock_stdout):
        self.app.start()
        self.assertIn("Todo 'Task 1' marked as done.", mock_stdout.getvalue())
        self.assertIn("Exiting application. Goodbye!", mock_stdout.getvalue())

    @patch('sys.stdout', new_callable=StringIO)
    @patch('builtins.input', side_effect=['3', '5'])
    def test_toggle_todo_empty_list(self, mock_input, mock_stdout):
        self.app.start()
        self.assertIn("No todos found!", mock_stdout.getvalue())
        self.assertIn("Exiting application. Goodbye!", mock_stdout.getvalue())

    @patch('sys.stdout', new_callable=StringIO)
    @patch('builtins.input', side_effect=['1', 'Task 1', '4', '1', '5'])
    def test_remove_todo_through_app(self, mock_input, mock_stdout):
        self.app.start()
        self.assertIn("Todo 'Task 1' removed.", mock_stdout.getvalue())
        self.assertIn("Exiting application. Goodbye!", mock_stdout.getvalue())

    @patch('sys.stdout', new_callable=StringIO)
    @patch('builtins.input', side_effect=['4', '5'])
    def test_remove_todo_empty_list(self, mock_input, mock_stdout):
        self.app.start()
        self.assertIn("No todos found!", mock_stdout.getvalue())
        self.assertIn("Exiting application. Goodbye!", mock_stdout.getvalue())

    @patch('sys.stdout', new_callable=StringIO)
    @patch('builtins.input', side_effect=['6', '5'])
    def test_invalid_choice(self, mock_input, mock_stdout):
        self.app.start()
        self.assertIn("Invalid choice. Please try again.", mock_stdout.getvalue())
        self.assertIn("Exiting application. Goodbye!", mock_stdout.getvalue())

    @patch('sys.stdout', new_callable=StringIO)
    @patch('builtins.input', side_effect=['1', 'Task 1', '3', '2', '5'])
    def test_toggle_invalid_index(self, mock_input, mock_stdout):
        self.app.start()
        self.assertIn("Invalid todo index.", mock_stdout.getvalue())
        self.assertIn("Exiting application. Goodbye!", mock_stdout.getvalue())

    @patch('sys.stdout', new_callable=StringIO)
    @patch('builtins.input', side_effect=['1', 'Task 1', '4', '2', '5'])
    def test_remove_invalid_index(self, mock_input, mock_stdout):
        self.app.start()
        self.assertIn("Invalid todo index.", mock_stdout.getvalue())
        self.assertIn("Exiting application. Goodbye!", mock_stdout.getvalue())

    @patch('sys.stdout', new_callable=StringIO)
    @patch('builtins.input', side_effect=['1', 'Task 1', '2', '1','3','1', '5'])
    def test_menu_flow(self, mock_input, mock_stdout):
        self.app.start()
        output = mock_stdout.getvalue()
        self.assertIn('Welcome to Simple Todo List!', output)
        self.assertIn('--- Menu ---', output)
        self.assertIn('1. Add Todo', output)
        self.assertIn('2. View Todos', output)
        self.assertIn('3. Toggle Todo Status', output)
        self.assertIn('4. Remove Todo', output)
        self.assertIn('5. Exit', output)
        self.assertIn('Current todos: 1', output)
        self.assertIn('[] Task 1', output)
        self.assertIn('Todo \'Task 1\' marked as done.', output)
        self.assertIn("Exiting application. Goodbye!", output)