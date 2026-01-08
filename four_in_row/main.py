def make_board(weight=7, height=6):
    return [['.' for _ in range(weight)] for _ in range(height)]

def legal_cols(board):
    w = len(board[0])
    return [c for c in range(w) if board[0][c] == '.']

def drop(board, col, token):
    h, w = len(board), len(board[0])
    if col not in range(w): raise ValueError('bad column')
    for y in range(h-1, -1, -1):
        if board[y][col] == '.':
            board[y][col] = token
            return col, y
    raise ValueError('column is full')

def won(board, x, y):
    h, w, t = len(board), len(board[0]), board[x][y]
    if t == '.': return False
    def count(dx, dy):
        c = 1
        for s in (1, -1):
            i = 1
            while 0 <= x+s*dx*i < w and 0 <= y+s*dy*i < h and board[y+s*dy*i][x+s*dx*i] == t:
                c += 1
                i += 1
        return c
    return any(count(dx, dy) >= 4 for dx, dy in [(1, 0), (0, 1), (1, 1), (1, -1)])

def pc_random(board):
    import random
    return random.choice(legal_cols(board))

B = make_board()
x, y = drop(B, pc_random(B), 'X')
if won(B, x, y): print('X wins')