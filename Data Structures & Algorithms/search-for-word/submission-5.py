class Solution:
    def exist(self, board: List[List[str]], word: str) -> bool:
        ROWS = len(board)
        COLS = len(board[0])
        n = len(word)

        def backtrack(idx, row, col):
            if idx == n:
                return True

            if (row < 0 or col < 0
                or row >= ROWS or col >= COLS
                or board[row][col] == "#"
                or board[row][col] != word[idx]):
                return False
            
            temp = board[row][col]
            board[row][col] = "#"
            res = (backtrack(idx + 1, row + 1, col)
            or backtrack(idx + 1, row, col + 1)
            or backtrack(idx + 1, row - 1, col)
            or backtrack(idx + 1, row, col - 1))
            board[row][col] = temp
            return res
        
        for r in range(ROWS):
            for c in range(COLS):
                if backtrack(0, r, c):
                    return True
        return False


