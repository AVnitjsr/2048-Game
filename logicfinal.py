import random


def start_game():
    return [[0] * 4 for _ in range(4)]


def add_new_2(mat):
    empty_cells = [
        (row, col)
        for row in range(4)
        for col in range(4)
        if mat[row][col] == 0
    ]
    if not empty_cells:
        return False

    row, col = random.choice(empty_cells)
    mat[row][col] = 2
    return True


def get_current_state(mat, check_win=True):
    if check_win:
        for i in range(4):
            for j in range(4):
                if mat[i][j] == 2048:
                    return "WON"

    for i in range(4):
        for j in range(4):
            if mat[i][j] == 0:
                return "GAME NOT OVER"

    for i in range(3):
        for j in range(3):
            if mat[i][j] == mat[i + 1][j] or mat[i][j] == mat[i][j + 1]:
                return "GAME NOT OVER"

    for j in range(3):
        if mat[3][j] == mat[3][j + 1]:
            return "GAME NOT OVER"

    for i in range(3):
        if mat[i][3] == mat[i + 1][3]:
            return "GAME NOT OVER"

    return "LOST"


def compress(mat):
    changed = False
    new_mat = [[0] * 4 for _ in range(4)]
    for i in range(4):
        pos = 0
        for j in range(4):
            if mat[i][j] != 0:
                new_mat[i][pos] = mat[i][j]
                if j != pos:
                    changed = True
                pos += 1
    return new_mat, changed


def merge(mat):
    changed = False
    for i in range(4):
        for j in range(3):
            if mat[i][j] != 0 and mat[i][j] == mat[i][j + 1]:
                mat[i][j] *= 2
                mat[i][j + 1] = 0
                changed = True
    return mat, changed


def reverse(mat):
    return [row[::-1] for row in mat]


def transpose(mat):
    return [list(row) for row in zip(*mat)]


def move_left(grid):
    new_grid, changed1 = compress(grid)
    new_grid, changed2 = merge(new_grid)
    new_grid, changed3 = compress(new_grid)
    return new_grid, changed1 or changed2 or changed3


def move_up(grid):
    transposed_grid = transpose(grid)
    new_grid, changed = move_left(transposed_grid)
    return transpose(new_grid), changed


def move_down(grid):
    transposed_grid = transpose(grid)
    reversed_grid = reverse(transposed_grid)
    new_grid, changed = move_left(reversed_grid)
    final_grid = reverse(new_grid)
    return transpose(final_grid), changed


def move_right(grid):
    reversed_grid = reverse(grid)
    new_grid, changed = move_left(reversed_grid)
    return reverse(new_grid), changed
