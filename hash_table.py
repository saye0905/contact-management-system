class Contact:
    def __init__(self, name, number):
        self.name = name
        self.number = number

    def __str__(self):
        return f"{self.name}: {self.number}"
    
    pass # Delete this line when implementing the class

class Node:
    def __init__(self, key, value):
        self.key = key  # Contact name
        self.value = value  # Contact object
        self.next = None  # Link to next node
   
    pass # Delete this line when implementing the class

cclass HashTable:
    def __init__(self, size):
        self.size = size
        self.data = [None] * size  # Array of linked lists

    def hash_function(self, key):
        return sum(ord(char) for char in key) % self.size

    def insert(self, key, number):
        index = self.hash_function(key)
        new_contact = Contact(key, number)
        node = self.data[index]

        if node is None:
            self.data[index] = Node(key, new_contact)
        else:
            current = node
            while current:
                if current.key == key:
                    current.value = new_contact  # Update number
                    return
                if current.next is None:
                    break
                current = current.next
            current.next = Node(key, new_contact)

    def search(self, key):
        index = self.hash_function(key)
        current = self.data[index]
        while current:
            if current.key == key:
                return current.value
            current = current.next
        return None

    def print_table(self):
        for i, node in enumerate(self.data):
            print(f"Index {i}:", end=" ")
            if not node:
                print("Empty")
            else:
                current = node
                while current:
                    print(f"- {current.value}", end=" ")
                    current = current.next
                print()
    
    pass # Delete this line when implementing the class
if __name__ == "__main__":
    table = HashTable(10)
    table.print_table()

    table.insert("John", "909-876-1234")
    table.insert("Rebecca", "111-555-0002")
    table.print_table()

    print("\nSearch result:", table.search("John"))

    # Collision test
    table.insert("Amy", "111-222-3333")
    table.insert("May", "222-333-1111")  # May collide with Amy
    table.print_table()

    # Duplicate key test
    table.insert("Rebecca", "999-444-9999")
    table.print_table()

    # Search for missing contact
    print("\nSearch result:", table.search("Chris"))  # None
# Test your hash table implementation here. 
