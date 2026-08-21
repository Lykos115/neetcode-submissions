class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:

        # check rows
        def checkRows(row: List[str]) -> bool:
            digits = set()
            for cell in row:
                if cell.isdigit() and cell in digits:
                    return False
                if cell.isdigit() and cell not in digits:
                    digits.add(cell)
            return True
        def checkCols(board: List[List[str]], col: int) -> bool:
            digits = set()
            for i in range(len(board)):
                cell = board[i][col]
                if cell.isdigit() and cell in digits:
                    return False
                if cell.isdigit() and cell not in digits:
                    digits.add(cell)
            return True

        def checkGrid(board: List[List[str]], col: int, row: int):
            digits = set()
            for i in range(col, col + 3):
                for j in range(row, row + 3):
                    cell = board[i][j]
                    if cell.isdigit() and cell in digits:
                        return False
                    if cell.isdigit() and cell not in digits:
                        digits.add(cell)
            return True
        
        for i in range(0, 9, 3):
            for j in range(0, 9, 3):
                valid = checkGrid(board,i, j)
                if not valid: return False


        for i in range(len(board)):
            valid = checkCols(board, i)
            if not valid: return False

        for row in board:
            valid = checkRows(row)
            if not valid: return False

        return True
        