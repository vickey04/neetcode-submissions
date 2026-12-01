class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        totalRows, totalCols = len(matrix), len(matrix[0])
        row, col = 0, totalCols - 1

        while row < totalRows and col >= 0:
            if target > matrix[row][col]:
                row += 1
            elif target < matrix[row][col]:
                col -= 1
            else:
                return True
        return False
