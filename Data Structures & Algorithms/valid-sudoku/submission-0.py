class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        rows = [set() for _ in range(9)]
        cols = [set() for _ in range(9)]
        boxes = [[set() for _ in range(3)] for _ in range(3)]
        for r in range(9):
            for c in range(9):
                num = board[r][c]

                if num == ".":
                    continue
                
                box = boxes[r // 3][c //3]

                if num in rows[r] or num in cols[c] or num in box:
                    return False

                rows[r].add(num)
                cols[c].add(num)
                box.add(num)

        return True