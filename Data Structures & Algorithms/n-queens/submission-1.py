class Solution:
    def solveNQueens(self, n: int) -> List[List[str]]:
        colSet = set()
        fwDiagSet = set()
        bwDiagSet = set()
        res = []
        board = [["."] * n for _ in range(n)]

        def backtrack(row):
            if row == n:
                sol = ["".join(row) for row in board]
                res.append(sol)
                return
            
            for col in range(n):
                if (col not in colSet 
                and (row + col) not in fwDiagSet 
                and (row - col) not in bwDiagSet):
                    colSet.add(col)
                    fwDiagSet.add(row + col)
                    bwDiagSet.add(row - col)
                    board[row][col] = "Q"
                    backtrack(row + 1)
                    board[row][col] = "."
                    colSet.remove(col)
                    fwDiagSet.remove(row + col)
                    bwDiagSet.remove(row - col)

        backtrack(0)
        return res
