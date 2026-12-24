class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        for row in board:
            seen = set()
            for num in row:
                if num == ".":
                    continue
                if num in seen:
                    return False
                else:
                    seen.add(num)
        
        for col in range(9):
            seen = set()
            for row in range(9):
                num = board[row][col]
                if num == ".":
                    continue
                if num in seen:
                    return False
                else:
                    seen.add(num)
        
        seen = {}
        for r in range(9):
            for c in range(9):
                num = board[r][c]
                if num == ".":
                    continue
                box_code = (r//3, c//3)
                box = seen.setdefault(box_code, set())
                if num in box:
                    return False
                else: 
                    box.add(num)
        return True

