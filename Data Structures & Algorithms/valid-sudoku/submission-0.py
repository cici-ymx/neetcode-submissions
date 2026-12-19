class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        # rows
        for row in range(9):
            seen = set()
            for n in range(9):
                num = board[row][n]
                if num == ".":
                    continue
                if num in seen:
                    return False
                else:
                    seen.add(num)

        # columns
        for col in range(9):
            seen = set()
            for n in range(9):
                num = board[n][col]
                if num == ".":
                    continue
                if num in seen:
                    return False
                else:
                    seen.add(num)

        # boxes
        seen = {}
        for r in range(9):
            for c in range(9):
                num = board[r][c]
                if num == ".":
                    continue
                box_code = (r//3, c//3)
                if box_code not in seen: 
                    seen[box_code] = set()
                if num in seen[box_code]:
                    return False
                else:
                    seen[box_code].add(num)

        return True

