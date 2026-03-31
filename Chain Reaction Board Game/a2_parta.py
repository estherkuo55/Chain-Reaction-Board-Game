#    Main Author(s): Heqing Xu
#    Main Reviewer(s):

class HashTable:
    # You cannot change the function prototypes below. Other than that
    # how you implement the class is your choice as long as it is a hash table

    def __init__(self, cap=32):
        self.cap = cap
        self.the_table = [None] * self.cap
        self.length = 0
        self.max_load_factor = 0.70

    def insert(self, key, value):
        """Inserts key-value pair. Returns False if key exists, else True. If load factor exceeds 0.7, doubles table size."""
        if self.search(key) is not None:
            return False

        if (self.length + 1) / self.cap >= self.max_load_factor:
            self._grow()

        index = hash(key) % self.cap
        while self.the_table[index] is not None:
            index = self._hash(index)

        self.the_table[index] = (key, value)
        self.length += 1
        return True

    def modify(self, key, value):
        """Updates value for existing key. Returns True if successful, False if key not found."""
        index = hash(key) % self.cap
        start_index = index

        while self.the_table[index] is not None:
            if self.the_table[index][0] == key:
                self.the_table[index] = (key, value)
                return True
            index = self._hash(index)
            if index == start_index:
                break
        return False

    def remove(self, key):
        """Removes key-value pair if key exists. Returns True if successful, else False."""
        for i in range(self.cap):
            if self.the_table[i] and self.the_table[i][0] == key:
                self.the_table[i] = None
                self.length -= 1
                return True
        return False

    def search(self, key):
        """Returns value associated with key, or None if not found."""
        for item in self.the_table:
            if item and item[0] == key:
                return item[1]
        return None

    def capacity(self):
        """Returns current table capacity."""
        return self.cap

    def __len__(self):
        """Returns the number of stored records."""
        return self.length

    def _grow(self):
        """Doubles the table capacity and rehashes all key-value pairs."""
        old_table = self.the_table
        self.cap *= 2
        self.the_table = [None] * self.cap
        self.length = 0
        for item in old_table:
            if item is not None:
                self.insert(*item)

    def _hash(self, key):
        """Calculates the next index to handle collisions."""
        return (key + 1) % self.cap


