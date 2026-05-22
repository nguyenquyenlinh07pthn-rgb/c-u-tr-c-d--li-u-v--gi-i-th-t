def is_safe(board , row, col, n ):
    """
    kiểm tra đặt quân hậu ở (row,col)có hợp lệ không 
    board: danh sách vị trí cột của quân hậu ở mỗi hàng 
    """
    # kiểm tra tất cả các hàng trước đó
    for prev_row in range(row):
        prev_col = board[prev_row]
        # kiểm tra cùng cột 
        if prev_col ==col:
            return False
        # kiểm tra đường chéo 
        if abs(prev_row-row) ==abs(prev_col-col):
            return False
        
    return True
def solve_n_queens(n):
    """
   tìm tất cả cách đặt N quân hậu 
    """
    results = []
    board = []
    def backtrack(row):
        if row == n:
            results.append(board.copy())
            return
        for col in range(n):
            if is_safe(board, row, col, n):
                board.append(col)
                backtrack(row + 1)
                board.pop()

    backtrack(0)
    return results
def print_board(solution , n):
    """
    in bàn cờ N *N với quân hậu
    solution:danh sách [col0,col1,...,coln-1]
    """
    for