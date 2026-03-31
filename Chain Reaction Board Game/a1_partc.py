# Copy over your a1_partc.py file here
#    Main Author(s): Esther Kuo
#    Main Reviewer(s):


class Stack:
    def __init__(self, cap=10):
        self.stack = [None] * cap
        self._size = 0
        self._capacity = cap

    def capacity(self):
        return self._capacity

    def push(self, data):
        # check if the stack is full
        if self._size == self._capacity:
            self._resize(2 * self._capacity)
        self.stack[self._size] = data
        self._size += 1

    def pop(self):
        if self.is_empty():
            raise IndexError('pop() used on empty stack')
        # removes the newest value
        self._size -= 1
        data = self.stack[self._size]
        self.stack[self._size] = None
        return data

    def get_top(self):
        if self.is_empty():
            return None
        return self.stack[self._size - 1]

    def is_empty(self):
        # true: stack is empty
        return self._size == 0

    def __len__(self):
        return self._size

    def _resize(self, new_capacity):
        new_stack = [None] * new_capacity
        for i in range(self._size):
            new_stack[i] = self.stack[i]
        self.stack = new_stack
        self._capacity = new_capacity


class Queue:
    def __init__(self, cap=10):
        self.queue = [None] * cap
        self.front = 0
        self._size = 0
        self._capacity = cap

    def capacity(self):
        return self._capacity

    def enqueue(self, data):
        if self._size == self._capacity:
            self._resize(2 * self._capacity)
        back_index = (self.front + self._size) % self._capacity
        self.queue[back_index] = data
        self._size += 1

    def dequeue(self):
        if self.is_empty():
            raise IndexError('dequeue() used on empty queue')
        # remove the oldest value
        data = self.queue[self.front]
        self.queue[self.front] = None
        self.front = (self.front + 1) % self._capacity
        self._size -= 1
        return data

    def get_front(self):
        if self.is_empty():
            return None
        return self.queue[self.front]

    def is_empty(self):
        return self._size == 0

    def __len__(self):
        return self._size

    def _resize(self, new_capacity):
        new_queue = [None] * new_capacity
        for i in range(self._size):
            new_queue[i] = self.queue[(self.front + i) % self._capacity]
        self.queue = new_queue
        self.front = 0
        self._capacity = new_capacity


class Deque:
    def __init__(self, cap=10):
        self.deque = [None] * cap
        self.front = 0
        self._size = 0
        self._capacity = cap

    def capacity(self):
        return self._capacity

    def push_front(self, data):
        if self._size == self._capacity:
            self._resize(2 * self._capacity)
        self.front = (self.front - 1) % self._capacity
        self.deque[self.front] = data
        self._size += 1

    def push_back(self, data):
        if self._size == self._capacity:
            self._resize(2 * self._capacity)
        back_index = (self.front + self._size) % self._capacity
        self.deque[back_index] = data
        self._size += 1

    def pop_front(self):
        if self.is_empty():
            raise IndexError('pop_front() used on empty deque')
        # remove the front value
        data = self.deque[self.front]
        self.deque[self.front] = None
        self.front = (self.front + 1) % self._capacity
        self._size -= 1
        return data

    def pop_back(self):
        if self.is_empty():
            raise IndexError('pop_back() used on empty deque')
        # remove the back value
        back_index = (self.front + self._size - 1) % self._capacity
        data = self.deque[back_index]
        self.deque[back_index] = None
        self._size -= 1
        return data

    def get_front(self):
        if self.is_empty():
            return None
        return self.deque[self.front]

    def get_back(self):
        if self.is_empty():
            return None
        back_index = (self.front + self._size - 1) % self._capacity
        return self.deque[back_index]

    def is_empty(self):
        return self._size == 0

    def __len__(self):
        return self._size

    def __getitem__(self, k):
        if k < 0 or k >= self._size:
            raise IndexError('Index out of range')
        
        return self.deque[(self.front + k) % self._capacity]

    def _resize(self, new_capacity):
        new_deque = [None] * new_capacity
        for i in range(self._size):
            new_deque[i] = self.deque[(self.front + i) % self._capacity]
        self.deque = new_deque
        self.front = 0
        self._capacity = new_capacity