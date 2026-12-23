class NumMatrix:

    def __init__(self, matrix: List[List[int]]):
        self.matrix = matrix

        r = len(self.matrix)
        c = len(self.matrix[0])

        i,j,x,y = 0,1,0,0
        
        

        if c == 1:
            i,j = 1,0

        while i<r:
            self.matrix[i][j] += self.matrix[x][y]
            x = i
            y = j
            
            if j == c-1:
                j = 0
                i += 1
            else:
                j+=1

        
            
        

    def sumRegion(self, row1: int, col1: int, row2: int, col2: int) -> int:
        s = 0
        c = len(self.matrix[0])

        for i in range(row1, row2 + 1):
            if col1 > 0:
                # Normal case: subtract the cell to the left in the same row
                prev = self.matrix[i][col1 - 1]
            elif i > 0:
                # col1 == 0 (not first row): subtract the end of the previous row
                prev = self.matrix[i - 1][c - 1]
            else:
                # col1 == 0 and i == 0 (very first cell of matrix): nothing before it
                prev = 0

            s += self.matrix[i][col2] - prev

        return s
        


# Your NumMatrix object will be instantiated and called as such:
# obj = NumMatrix(matrix)
# param_1 = obj.sumRegion(row1,col1,row2,col2)