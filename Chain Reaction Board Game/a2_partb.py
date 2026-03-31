def copy_board(board):
        current_board = []
        height = len(board)
        for i in range(height):
            current_board.append(board[i].copy())
        return current_board


# this function is your evaluation function for the board
def evaluate_board (board, player):
    score = 0
    for row in board:
        for cell in row:
            # Check if the cell contains a piece of the current player
            if cell == player:
                score += 1
            # Check if the cell contains a piece of the opponent player
            elif cell == -player:
                score -= 1
    return score

class GameTree:
    class Node:
        def __init__(self, board, depth, player, tree_height = 4):
            self.board = copy_board(board)
            self.depth = depth
            self.player = player
            self.child = [] # Store children nodes
            if depth < tree_height:
                self.generate_child(tree_height)

        # Generate children nodes
        def generate_child(self, tree_height):
            height = len(self.board) # Board's row
            width = len(self.board[0]) # Board's columns
            for row in range(height):
                for col in range(width):
                    # If empty, create a new board with current player's piece
                    if self.board[row][col] == 0:
                        new_board = copy_board(self.board)
                        new_board[row][col] = self.player # Place current player's piece
                        # Create new children node and update info
                        self.child.append(GameTree.Node(new_board, self.depth + 1, -self.player, tree_height))

    def __init__(self, board, player, tree_height = 4):
        self.player = player
        self.root = self.Node(board, 0, player, tree_height)

    # Algorithm of minimax    
    def minimax(self, node, max_player):
        # Base case
        if len(node.child) == 0 or node.depth == 3:
            return evaluate_board(node.board, self.player)
        
        if max_player:
            max_evaluation = float('-inf') # Set as negative infinity
            for child in node.child:
                eval = self.minimax(child, False) # Recursive the child node and set to False
                max_evaluation = max(max_evaluation, eval)
            return max_evaluation
        else:
            min_evaluation = float('inf') # Set as positive infinity
            for child in node.child:
                eval = self.minimax(child, True) # Recursive the child node and set to True
                min_evaluation = min(min_evaluation, eval)
            return min_evaluation

    # this function is a pure stub.  It is here to ensure the game runs.  Once you complete
    # the GameTree, you will use it to determine what to return.
    def get_move(self):
        best_move = None
        best_score = float('-inf')
        for child in self.root.child:
            score = self.minimax(child, False)
            if score > best_score: # Check if current score greater than best score
                best_score = score
                max_value = float('-inf')
                max_row_index = 0
                max_col_index = 0
                for i in range(len(child.board)):
                    for j in range(len(child.board[0])):
                        # Check if cell multiplied by the player's piece is greater than max value
                        if child.board[i][j] * self.player > max_value:
                            # Update
                            max_value = child.board[i][j] * self.player
                            max_row_index = i
                            max_col_index = j
                best_move = (max_row_index, max_col_index)
        return best_move
   
    def clear_tree(self):
        self.root = None     