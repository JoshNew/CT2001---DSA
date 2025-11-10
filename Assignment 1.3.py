class Node:
    def __init__(self, data):
        self.data = data
        self.next = None

class Stack:
    def __init__(self):
        self.top = None
        self.size = 0

    def isEmpty(self):
        return self.size == 0
    
    def get_size(self):
        return self.size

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
    
def in2preS(expr):
    #algorithm
    #https://raj457036.github.io/Simple-Tools/prefixAndPostfixConvertor.html
    # Step 1: Reverse the input string and interchange left and right parentheses
    expr.reverse()
    for i in range(len(expr)):
        if expr[i] == '(':
            expr[i] = ')'
        elif expr[i] == ')':
            expr[i] = '('

    # Precedence function within in2preS
    def precedence(O):
        if O == '**':
            return 3
        elif O == '*' or O == '/':
            return 2
        elif O == '+' or O == '-':
            return 1
        else:
            return 0

    s = Stack()
    post_fix = []

    # Step 2: Add ")" to the end of the infix expression
    expr.append(')')

    # Step 3: Push "(" onto the stack
    s.push('(')

    # Step 4: Scan the reversed infix expression
    for charater in expr:
        # Step 4.1: Push "(" onto the stack
        if charater == '(':
            s.push(charater)

        # Step 4.2: Add operands to the postfix expression
        elif charater.isdigit():
            post_fix.append(charater)

        # Step 4.3: Handle ")" by popping until "(" is found
        elif charater == ')':
            while not s.isEmpty() and s.peek() != '(':
                post_fix.append(s.peek())
                s.pop()
            s.pop()  # Discard the '('

        # Step 4.4: Handle operators
        else:
            while (not s.isEmpty() and
                   precedence(s.peek()) > precedence(charater)):
                post_fix.append(s.peek())
                s.pop()
            s.push(charater)

    # Step 5: Pop the remaining elements from the stack
    while not s.isEmpty():
        post_fix.append(s.peek())
        s.pop()

    # Step 7: Reverse the postfix expression to get the prefix expression
    #postfix.reverse()

    # Now push the reversed prefix expression onto a stack
    result_stack = Stack()
    for charater in post_fix:
        result_stack.push(charater)

    return result_stack


   

def main():
    #Sample infix = "( 1 + 5 * 2 ** 2 + 2 ) + 7 ** 2 ** 2 - 5 / 8 + 3 * 2 - ( 3 + 5 ** 2 )"
    infix = input()
    prefix = in2preS(list(infix.split(' ')))
    while not prefix.isEmpty():
        print(prefix.peek(),end="")
        prefix.pop()

if __name__ == "__main__":
    main()