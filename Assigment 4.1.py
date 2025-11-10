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

def hash1(key):
    return key % TABLESIZE

def hash2(key):
    return (key % PRIME) + 1

#https://stackoverflow.com/questions/75734075/open-addressing-of-double-hashing

def hash_insert(key, hash_table):
    hash_value = hash1(key)
    insert_at = -1
    i = 0
    comparisons = 0

    while hash_table[hash_value].indicator == Marker.USED and hash_table[hash_value].key != key and i < TABLESIZE:
        hash_value = (hash_value + hash2(key)) % TABLESIZE
        i += 1
        comparisons += 1

    if i >= TABLESIZE:
        return comparisons  # Table is full, count initial comparison

    insert_at = hash_value  # Save the insertion point first
    # We will continue probing till the end (i.e. hitting an EMPTY slot)
    # to check if the key is indeed not in the hash_table

    while hash_table[hash_value].indicator != Marker.EMPTY and i < TABLESIZE:
        if hash_table[hash_value].indicator == Marker.USED:  # Do a key compare if slot is in use
            comparisons += 1
            if hash_table[hash_value].key == key:  # Key already exists
                return -1
        hash_value = (hash_value + hash2(key)) % TABLESIZE
        i += 1

    hash_table[insert_at].key = key
    hash_table[insert_at].indicator = Marker.USED
    return comparisons  # Count initial comparison

def hash_delete(key, hash_table):
    hash_value = hash1(key)
    i = 0
    comparisons = 0  # Number of comparisons should start from 0

    while hash_table[hash_value].indicator != Marker.EMPTY and i < TABLESIZE:
        if hash_table[hash_value].indicator == Marker.USED:
            comparisons += 1  # Only compare when the slot is USED
            if hash_table[hash_value].key == key:
                hash_table[hash_value].indicator = Marker.DELETED
                return comparisons
        hash_value = (hash_value + hash2(key)) % TABLESIZE
        i += 1

    return -1  # Key not found


def print_table(hash_table):
    for i in range(TABLESIZE):
        marker = '*' if hash_table[i].indicator == Marker.DELETED else ' '
        print(f"{i}: {hash_table[i].key} {marker}")

def main():
    hash_table = [HashSlot() for _ in range(TABLESIZE)]

    print("============= Hash Table ============")
    print("|1. Insert a key to the hash table  |")
    print("|2. Delete a key from the hash table|")
    print("|3. Print the hash table            |")
    print("|4. Quit                            |")
    print("=====================================")
    
    while True:
        opt = int(input("Enter selection: "))
        if opt == 4:
            break

        if opt == 1:
            key = int(input("Enter a key to be inserted: "))
            comparison = hash_insert(key, hash_table)
            if comparison < 0:
                print("Duplicate key")
            elif comparison < TABLESIZE:
                print(f"Insert: {key} Key Comparisons: {comparison}")
            else:
                print(f"Key Comparisons: {comparison}. Table is full.")
        
        elif opt == 2:
            key = int(input("Enter a key to be deleted: "))
            comparison = hash_delete(key, hash_table)
            if comparison < 0:
                print(f"{key} does not exist.")
            elif comparison <= TABLESIZE:
                print(f"Delete: {key} Key Comparisons: {comparison}")
            else:
                print("Error")
        
        elif opt == 3:
            print_table(hash_table)

if __name__ == "__main__":
    main()