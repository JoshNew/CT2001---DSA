class BTNode:
    def __init__(self, nodeV):
        self.nodeV = nodeV
        self.left = None
        self.right = None

class QueueNode:
    def __init__(self, node):
        self.node = node
        self.next = None

class Queue:
    def __init__(self):
        self.size = 0
        self.head = None
        self.tail = None

    def enqueue(self, node):
        newNode = QueueNode(node)
        if self.is_empty():
            self.head = newNode
        else:
            self.tail.next = newNode
        self.tail = newNode
        self.size += 1

    def dequeue(self):
        if self.head is None:
            return None
        else:
            temp = self.head
            self.head = self.head.next
            if self.head is None:
                self.tail = None
            self.size -= 1
            return temp.node

    def get_front(self):
        if self.head is not None:
            return self.head.node
        return None

    def is_empty(self):
        return self.size == 0

def printBTNode(root, space, left):
    if root is not None:
        for i in range(space - 1):
            print("|\t", end="")

        if space > 0:
            if left == 1:
                print("|---", end="")
            else:
                print("|___", end="")

        print(root.nodeV)
        space += 1
        printBTNode(root.left, space, 1)
        printBTNode(root.right, space, 0)

def twoNodesCost(root, nodeV1, nodeV2):
    def find_path(node, target, path): # Create a binary search tree
        if not node: #if its empty return
            return
        
        path.append(node.nodeV) #append the node value to the path
        
        if node.nodeV == target: #if the node value is equal to the target node value return the path
            return path
        
        left_path = find_path(node.left, target, path.copy()) #recursively call the function to find the path
        if left_path:
            return left_path
        
        right_path = find_path(node.right, target, path.copy()) #recursively call the function to find the path
        if right_path:
            return right_path
        
        return

    path1 = find_path(root, nodeV1, [])
    path2 = find_path(root, nodeV2, [])

    if not path1 or not path2:
        return  # One or both nodes not found
    i = 0
    
    while i < len(path1) and i < len(path2) and path1[i] == path2[i]:
        i += 1

    # Calculate the sum of the path
    total_sum = sum(path1[i-1:]) + sum(path2[i:])
    
    return total_sum



def main():
    root = BTNode(None)
    q = Queue()
    q.enqueue(root)

    while not q.is_empty():
        nodeV, opL, opR = input().split()
        nodeV = int(nodeV)
        node = q.get_front()
        q.dequeue()
        node.nodeV = nodeV

        if opL != '@':
            node.left = BTNode(None)
            q.enqueue(node.left)
        else:
            node.left = None

        if opR != '@':
            node.right = BTNode(None)
            q.enqueue(node.right)
        else:
            node.right = None

    v1, v2 = map(int, input().split())
    cost = twoNodesCost(root, v1, v2)

    printBTNode(root, 0, 0)

    print(f"Distance is {cost}")

if __name__ == "__main__":
    main()