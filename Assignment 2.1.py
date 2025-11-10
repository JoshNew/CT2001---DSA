class BTNode:
    def __init__(self, item=0):
        self.item = item
        self.left = None
        self.right = None

class StackNode:
    def __init__(self, data):
        self.data = data
        self.next = None

class Stack:
    def __init__(self):
        self.size = 0
        self.top = None

    def isEmpty(self):
        return self.top is None

    def push(self, data):
        new_node = StackNode(data)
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

#input -> prefix 
#output1 -> infix - normal order
#output2 -> postfix 

# 1. convert prefix to infix
# 2. convert infix to postfix
# 3. compute the any expression

# Function to check if a string can be converted to an integer
def is_number(s):
    try:
        int(s)  # Try converting the string to an integer
        return True  # If successful, return True
    except ValueError:
        return False  # If conversion fails, return False

# Function to create an expression tree from a prefix expression
def create_exp_tree(root, prefix):
    stack = Stack()  # Initialize a stack to hold tree nodes
    operators = set(['+', '-', '*', '/'])  # Define valid operators
    
    token = prefix.split()  # Split the prefix expression into tokens
    
    if not token:
        raise ValueError("Empty expression")  # Ensure the expression is not empty
    
    # Process tokens from right to left (reverse order for prefix expressions)
    for tokens in reversed(token):
        if tokens in operators:
            node = BTNode(tokens)  # Create a new node for the operator
            if stack.get_size() < 2:
                raise ValueError("Invalid expression: not enough operands")  # Check if there are enough operands
            node.left = stack.peek()  # Set the left child
            stack.pop()  # Pop the left operand from the stack
            node.right = stack.peek()  # Set the right child
            stack.pop()  # Pop the right operand from the stack
            stack.push(node)  # Push the new operator node onto the stack
        elif is_number(tokens):
            node = BTNode(int(tokens))  # Create a new node for the number
            stack.push(node)  # Push the number node onto the stack
        else:
            raise ValueError(f"Invalid token: {tokens}")  # Handle invalid tokens
    
    if stack.get_size() != 1:
        raise ValueError("Invalid expression: too many operands")  # Ensure there is exactly one node in the stack
    
    # Set the root of the tree
    root.item = stack.peek().item
    root.left = stack.peek().left
    root.right = stack.peek().right
    return root

# Function to print the expression tree in infix order (left-root-right)
def print_tree(node):
    if node:
        if node.left:
            print_tree(node.left)  # Recursively print left subtree
        print(node.item, end=" ")  # Print the current node's item
        if node.right:
            print_tree(node.right)  # Recursively print right subtree

# Function to print the expression tree in postfix order (left-right-root)
def print_tree_postfix(node):
    if node:
        print_tree_postfix(node.left)  # Recursively print left subtree
        print_tree_postfix(node.right)  # Recursively print right subtree
        print(node.item, end=" ")  # Print the current node's item

# Function to compute the value of the expression represented by the tree
def compute_tree(node):
    if not node:
        return 0  # Return 0 for null nodes
    if not node.left and not node.right:
        return node.item  # Return the value of leaf nodes (numbers)
    
    # Recursively compute values for left and right subtrees
    left_val = compute_tree(node.left)
    right_val = compute_tree(node.right)
    
    # Apply the operator at the current node to the values of left and right subtrees
    if node.item == '+':
        return left_val + right_val
    elif node.item == '-':
        return left_val - right_val
    elif node.item == '*':
        return left_val * right_val
    elif node.item == '/':
        return left_val / right_val

    
def main():
    #print("Enter a prefix expression\n")
    prefix = input()

    root = BTNode()
    create_exp_tree(root, prefix)

    #print("The Infix Expression:")
    print_tree(root)
    print()
    #print("\nThe Postfix (Reverse Polish) Expression:")
    print_tree_postfix(root)
    print("\n{:.2f}".format(compute_tree(root)))


if __name__ == "__main__":
    main()