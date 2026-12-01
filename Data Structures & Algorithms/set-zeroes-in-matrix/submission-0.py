# O(m + n) space
class Solution:
    def setZeroes(self, matrix: List[List[int]]) -> None:
        rows = len(matrix)
        cols = len(matrix[0])
        
        rflags = [1] * rows
        cflags = [1] * cols

        for r in range(rows):
            for c in range(cols):
                if matrix[r][c] == 0:
                    rflags[r] = 0
                    cflags[c] = 0
        
        for r in range(rows):
            for c in range(cols):
                if rflags[r] == 0 or cflags[c] == 0:
                    matrix[r][c] = 0