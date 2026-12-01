class Solution:
    def spiralOrder(self, matrix: List[List[int]]) -> List[int]:
        top = left = 0
        bottom, right = len(matrix), len(matrix[0])
        res = []

        while left < right and top < bottom:
            
            # top row
            for i in range(left, right):
                res.append(matrix[top][i])
            top += 1

            if top >= bottom:
                break
            
            # right column
            for i in range(top, bottom):
                res.append(matrix[i][right - 1])
            right -= 1

            if left >= right:
                break

            # bottom row
            for i in range(right - 1, left - 1, -1):
                res.append(matrix[bottom - 1][i])
            bottom -= 1

            # first column
            for i in range(bottom - 1, top - 1, -1):
                res.append(matrix[i][left])
            left += 1

        return res
        
