TABLESIZE = 37
PRIME = 13

class Marker:
    EMPTY = "EMPTY"
    USED = "USED"
    DELETED = "DELETED"

class HashSlot:
    def __init__(self):
        self.key = 0
        self.indicator = Marker.EMPTY
        self.next = -1

def hash_function(key):
    return key % TABLESIZE
    
def hash_insert(key, hash_table):
    index = hash_function(key) 
    
    if hash_table[index].indicator != Marker.USED:
        hash_table[index].key = key
        hash_table[index].indicator = Marker.USED
        hash_table[index].next = -1
        return index

    if hash_table[index].key == key:
        return -1  # Duplicate key

    # Find the last element in the chain
    last = index
    while hash_table[last].next != -1:
        last = hash_table[last].next
        if hash_table[last].key == key:
            return -1  # Duplicate key

    # Find an empty slot
    for i in range(1, TABLESIZE):
        new_index = (index + i) % TABLESIZE
        if hash_table[new_index].indicator != Marker.USED:
            hash_table[new_index].key = key
            hash_table[new_index].indicator = Marker.USED
            hash_table[new_index].next = -1
            hash_table[last].next = new_index
            return new_index

    return TABLESIZE  # Table is full

def hash_find(key, hash_table):
    index = hash_function(key)

    while index != -1:
        if hash_table[index].key == key:
            return index
        index = hash_table[index].next

    return -1  # Key not found


def main():
    hash_table = [HashSlot() for _ in range(TABLESIZE)]
    
    print("============= Hash Table ============")
    print("|1. Insert a key to the hash table  |")
    print("|2. Search a key in the hash table  |")
    print("|3. Print the hash table            |")
    print("|4. Quit                            |")
    print("=====================================")
    
    while True:
        opt = int(input("Enter selection: "))
        if opt == 4:
            break
        
        if opt == 1:
            key = int(input("Enter a key to be inserted: "))
            index = hash_insert(key, hash_table)
            if index < 0:
                print("Duplicate key")
            elif index < TABLESIZE:
                print(f"Insert {key} at index {index}")
            else:
                print("Table is full.")
        
        elif opt == 2:
            key = int(input("Enter a key for searching in the HashTable: "))
            index = hash_find(key, hash_table)
            if index != -1:
                print(f"{key} is found at index {index}.")
            else:
                print(f"{key} is not found.")
        
        elif opt == 3:
            print("index:\t key \t next")
            for i in range(TABLESIZE):
                print(f"{i}\t{hash_table[i].key}\t{hash_table[i].next}")

if __name__ == "__main__":
    main()