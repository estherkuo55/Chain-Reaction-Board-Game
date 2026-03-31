# Chain-Reaction-Board-Game
2D Strategy Game

## 1. Game Logic (Overflow Mechanism)
- Implement the board data structure using a 2D array.
- Design an overflow mechanism: distribute gems and change their color when neighbor conditions are met.
- Support chain reactions until the board stabilizes.

## 2. State Management and Data Structure
- Use a Queue to record board changes for simulation/animation.
- Use a Stack to store historical states for undo functionality.
- Implement custom Stack, Queue, and Deque structures to optimize data operations.

## 3. AI Decision-Making (Minimax Algorithm)
- Build a Game Tree to simulate possible future board states.
- AI chooses the maximum score, opponent chooses the minimum.
- Use DFS recursively with a simple evaluation function.

## 4. Game Flow Integration
- Combine player actions, AI decisions, and board updates.
- Ensure smooth gameplay and pass all test cases.
