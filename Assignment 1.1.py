#Assignment 1 Line Editor
# Write a python function lineEditor() to convert a line of words into multiple lines.
# The backspace is replaced by a (*). The shift key(only capitalized the next letter) is replace by a caret(^).
# The enter is replaced by a backslash(\). The hash(#) is used to delete the whole line.
# We can assume that these symbols are not used for any other purpose.
# Given a string, the lineEditor() should return a corrected string in a stack. The function should only use push() and pop() to store each cacter into the stack.

# sample input : \^Ever^^y*y person, ^genius\or idiot#^moron, has a right\tore#to reproduce ^h*himself.
# sample output : Every person, genius
# Moron, has a right
# to reproduce himself.


class Node:
    def __init__(self, data):
        self.data = data
        self.next = None

class Stack:
    def __init__(self):
        self.top = None
        self.size = 0

    def isEmpty(self):
        return self.top is None

    def push(self, data):
        new_node = Node(data)
        new_node.next = self.top
        self.top = new_node
        self.size += 1

    def pop(self):
        if self.isEmpty():
            raise IndexError("Pop from empty stack")
        self.top = self.top.next
        self.size -= 1

    def peek(self):
        if self.isEmpty():
            raise IndexError("Peek from empty stack")
        return self.top.data

    def get_size(self):
        return self.size
    

def lineEditor(input_string):
    main_s = Stack() #create a main stack
    temp_s = Stack() #create a temporary stack
    caps_next = False #initialize caps_next to False

    for charater in input_string: #loop through the input string
        if charater == '\\':  # Enter key
            while not main_s.isEmpty() and main_s.peek() != '\\': 
                temp_s.push(main_s.peek()) #push the top of the main stack to the temporary stack
                main_s.pop() #pop the top of the main stack

            if not main_s.isEmpty():
                main_s.pop()  # Remove the previous '\'

            while not temp_s.isEmpty():
                main_s.push(temp_s.peek())
                temp_s.pop()
            main_s.push('\n')

        elif charater == '^':  # Shift key
            caps_next = True

        elif charater == '*':  # Backspace
            if not main_s.isEmpty():
                main_s.pop()

        elif charater == '#':  # Delete whole line
            while not main_s.isEmpty() and main_s.peek() != '\n':
                main_s.pop()

        else:  # Regular character
            if caps_next:
                charater = charater.upper()
                caps_next = False
            main_s.push(charater)

    r = Stack() #create a result stack
    while not main_s.isEmpty(): #loop through the main stack
        r.push(main_s.peek()) #push the top of the main stack to the result stack
        main_s.pop() #pop the top of the main stack

    return r #return the result stack



def main():
    #Sample input: \^Ever^^y*y person, ^genius\or idiot#^moron, has a right\tore#to reproduce ^h*himself.
    input_string = input()
    output = lineEditor(input_string)
    while not output.isEmpty():
        print(output.peek(), end="")
        output.pop()
    
if __name__ == "__main__":
    main()