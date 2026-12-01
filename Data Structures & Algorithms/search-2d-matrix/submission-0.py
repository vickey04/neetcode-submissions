class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        top, bottom = 0, len(matrix) - 1
        col = len(matrix[0]) - 1

        while top <= bottom:
            mid = top + (bottom - top) // 2
            if target < matrix[mid][0]:
                bottom = mid - 1
            elif target > matrix[mid][col]:
                top = mid + 1
            else:
                break
        
        if top > bottom:
            return False


        left, right = 0, col
        while left <= right:
            center = left + (right - left) // 2
            if target < matrix[mid][center]:
                right = center - 1
            elif target > matrix[mid][center]:
                left = center + 1
            else:
                return True
        return False