class Node:
    def __init__(self,data):
        self.data = data
        self.next = None
        self.nxnx = None

class SpeLinkedList:
    def __init__(self):
        self.head = None
        self.size = 0

    def is_empty(self):
        return self.size == 0
    
    def get_size(self):
        return self.size
    
    def display_all(self):
        current = self.head
        while current:
            print(current.data,"-> ",end="")
            current = current.next
        print("None")

    def display_alter(self):
        current = self.head
        while current:
            print(current.data,"-> ",end="")
            current = current.nxnx
        print("None")
        if self.head:
            current = self.head.next
        while current:
            print(current.data,"-> ",end="")
            current = current.nxnx
        print("None")

    def insert(self,index,data):
        if index < 0 or index >self.size:
            raise IndexError("Index out of bounds")
        #Write your code here

        #Create a new node
        print("inserting new node data: " + str(data) + " at index: " + str(index))
        newNode = Node(data)

        #only for the very first node in the linked list
        if (self.size == 0):
            newNode.next = self.head
            self.head = newNode
        
        #if we are inserting at the front of the linked list, we need to reset the first node data
        elif (index == 0):
            newNode.next = self.head
            newNode.nxnx = self.head.next
            self.head = newNode

        else:
            #logic for processing next next node pointer
            #start updating next next only when there are at least 2 nodes in the linked list 
            if (self.size > 1):
                if (index == 1):
                    previousFirstIndexNode = self.head.next
                    newNode.next = previousFirstIndexNode
                    newNode.nxnx = previousFirstIndexNode.next
                    self.head.nxnx = newNode.next

                else:
                    oddNodePointer = self.head.next
                    evenNodePointer = self.head

                    for i in range(index - 2):
                        evenNodePointer = evenNodePointer.next
                        oddNodePointer = oddNodePointer.next

                    newNode.next = evenNodePointer.nxnx
                    newNode.nxnx = oddNodePointer.nxnx
 
                    evenNodePointer.nxnx = newNode
                    oddNodePointer.nxnx = newNode.next
                    # todo


            #logic for processing next pointer
            nodePointer = self.head #self.head is the first node data at index 0    
            print("first node data:", nodePointer.data)

            #loop through to find the previous node before the index 
            for i in range(index - 1):
                nodePointer = nodePointer.next

            #replace the next node of this previous node with the new node
            newNode.next = nodePointer.next
            nodePointer.next = newNode

        #return true when operation is successful
        self.size += 1
        return True

def main():
    ll=SpeLinkedList()
    while True:
        user_input = input()
        if user_input.lower()=='q':
            break
        index, data = map(int, user_input.split())
        ll.insert(index, data)
        ll.display_all()
        ll.display_alter()
        print("linked list size: ", ll.get_size())
    
if __name__ == "__main__":
    main()