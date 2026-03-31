import time
import random
from threading import Timer

class Stack:
    def __init__(self, cap=10):
        self.items = [None] * cap
        self.size = 0
        self.cap = cap

    def push(self, data):
        if self.size == self.cap:
            self.cap *= 2
            self.items += [None] * (self.cap - self.size)
        self.items[self.size] = data
        self.size += 1

    def pop(self):
        if self.is_empty():
            raise IndexError('pop() used on empty stack')
        self.size -= 1
        return self.items[self.size]

    def is_empty(self):
        return self.size == 0


class Queue:
    def __init__(self, cap=10):
        self.items = [None] * cap
        self.front = 0
        self.rear = 0
        self.size = 0
        self.cap = cap

    def enqueue(self, data):
        if self.size == self.cap:
            self.cap *= 2
            new_items = [None] * self.cap
            for i in range(self.size):
                new_items[i] = self.items[(self.front + i) % len(self.items)]
            self.items = new_items
            self.front = 0
            self.rear = self.size
        self.items[self.rear] = data
        self.rear = (self.rear + 1) % len(self.items)
        self.size += 1

    def dequeue(self):
        if self.is_empty():
            raise IndexError('dequeue() used on empty queue')
        data = self.items[self.front]
        self.front = (self.front + 1) % len(self.items)
        self.size -= 1
        return data

    def is_empty(self):
        return self.size == 0


class Game:
    def __init__(self):
        self.game_state_stack = Stack()
        self.ai_decision_queue = Queue()
        self.current_state = self.initialize_game_state()
        self.ai_smartness = 3  # Default AI depth (1 to 5)
        self.animation_delay = 0.5  # Default animation delay (in seconds)

    def initialize_game_state(self):
        return {
            'board': [],
            'player_turn': 1,
        }

    def save_state(self):
        self.game_state_stack.push(self.deep_copy(self.current_state))

    def undo_last_move(self):
        if self.game_state_stack.is_empty():
            print("No moves to undo!")
            return False
        self.current_state = self.game_state_stack.pop()
        print("Undo successful! It's now player", self.current_state['player_turn'], "'s turn.")
        return True

    def deep_copy(self, state):
        import copy
        return copy.deepcopy(state)

    def make_move(self, move):
        self.save_state()
        self.current_state['board'].append(move)
        self.current_state['player_turn'] = 3 - self.current_state['player_turn']
        print(f"Move {move} applied. It's now player {self.current_state['player_turn']}'s turn.")

    def display_state(self):
        print("Current game state:")
        print("Board:", self.current_state['board'])
        print("Player Turn:", self.current_state['player_turn'])

    def ai_make_move(self):
        """AI makes a move based on the current depth (smartness)."""
        print("AI is thinking...")
        self.build_decision_tree()
        best_move = self.select_best_move()
        self.animate_move(best_move)
        self.make_move(best_move)

    def build_decision_tree(self):
        """Build the AI decision tree based on smartness."""
        self.ai_decision_queue = Queue()  # Clear old decisions
        possible_moves = [f"AI: Move {i}" for i in range(1, 6)]
        for _ in range(self.ai_smartness):
            for move in possible_moves:
                self.ai_decision_queue.enqueue(move)

    def select_best_move(self):
        """Select the best move based on decision tree."""
        if self.ai_decision_queue.is_empty():
            return "AI: Default Move"
        return self.ai_decision_queue.dequeue()

    def animate_move(self, move):
        """Animate the move before applying it."""
        print(f"Animating move: {move}")
        time.sleep(self.animation_delay)  # Simulate animation delay
        print("Animation complete!")

    def adjust_ai_smartness(self, level):
        """Adjust the AI's decision-making depth."""
        if 1 <= level <= 5:
            self.ai_smartness = level
            print(f"AI smartness adjusted to level {level}.")
        else:
            print("AI smartness level must be between 1 and 5.")

    def adjust_animation_speed(self, delay):
        """Adjust the animation delay."""
        if delay > 0:
            self.animation_delay = delay
            print(f"Animation delay set to {delay} seconds.")
        else:
            print("Animation delay must be greater than 0.")
