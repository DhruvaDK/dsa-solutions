class Solution:
    def valid_sodoku(self,board):

        for row in board:
            if not self.check_row(row):
                return False
        for col in range(9):
            if not self.check_col(board,col):
                return False

        for row_start in range(0,9,3):
            for col_start in range(0,9,3):
                if not self.check_box(board,row_start,col_start):
                    return False
        return True       




    def check_row(self,row):
        seen=set()
        for num in row:
            if num ==".":
                continue
            if num in seen:
                return False
            seen.add(num)
        return True
    def check_col(self,board,col):
        seen=set()
        for i in range(9):
            cell=board[i][col]
            if cell==".":
                continue
            if cell in seen:
                return False
            seen.add(cell)
        return True
    def check_box(self,board,row_start,col_start):
        seen=set()
        for r in range(3):
            for c in range(3):
                cell = board[row_start+r][col_start+c]
                if cell ==".":
                    continue
                if cell in seen:
                    return False
                seen.add(cell)
        return True
   
c1=Solution()
print(c1.valid_sodoku(board =[
["5","3",".",".","7",".",".",".","."]
,["6",".",".","1","9","5",".",".","."]
,[".","9","8",".",".",".",".","6","."]
,["8",".",".",".","6",".",".",".","3"]
,["4",".",".","8",".","3",".",".","1"]
,["7",".",".",".","2",".",".",".","6"]
,[".","6",".",".",".",".","2","8","."]
,[".",".",".","4","1","9",".",".","5"]
,[".",".",".",".","8",".",".","7","9"]]))
