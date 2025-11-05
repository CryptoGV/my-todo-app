FILEPATH = "todos.txt"


def get_todos(filepath=FILEPATH):
    """ Read a text file and return the list of
        to-do items.
        """
    with open(filepath, 'r') as file_local:
        todos_local = file_local.readlines()
    return todos_local    


def write_todos(todos_arg, filepath=FILEPATH):
    """ Write the to-do items list in the text file."""
    with open(filepath, 'w') as file:
        file.writelines(todos_arg)

# the syntax below is used if we don't want to print "Hello" and get_todos() when running main.py
# in another words if functions.py is imported into main.py and we don't want to print "Hello" and get_todos() we use syntax below
# if we run functions.py directly than "Hello" and get_todos() will be printed
# __name__ is variable and it's value is __main__
# print(__name__) # when running main.py this will produce otput "functions"
if __name__ == "__main__":
    print("Hello")
    print(get_todos())