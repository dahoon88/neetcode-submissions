class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        # check no.1 (row)
        for row in board :
            if not self.check_valid(row):
                return False
        i, j = 0, 0

        # check no.2 (col)
        while i < 9 : 
            col = []
            while j < 9 : 
                col.append(board[i][j])
                j += 1
            if not self.check_valid(col):
                return False
            j = 0
            i += 1
        
        # check no.3 (3 * 3)
        

        return True    

    def check_valid(self, sudoku: List[str]) -> bool : 
        hash_set = set()
        for num in sudoku:
            if num != '.' : 
                if num in hash_set:
                    return False
                hash_set.add(num)
        return True