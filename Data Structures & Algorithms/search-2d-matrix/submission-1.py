class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        top = 0
        bottom = len(matrix) - 1

        while top <= bottom:
            mid_row = (top + bottom) // 2 # picks the middle row to check
            if target < matrix[mid_row][0]: # smaller than the mid row's first number
                bottom = mid_row - 1
            elif target > matrix[mid_row][-1]: # bigger than the mid row's last number
                top = mid_row + 1
            else: # when target is in mid_row
                break
        
        l = 0
        r = len(matrix[0]) - 1
        while l <= r:
            mid = (l + r) // 2
            if target < matrix[mid_row][mid]:
                r = mid - 1
            elif target > matrix[mid_row][mid]:
                l = mid + 1
            else:
                return True
        
        return False


