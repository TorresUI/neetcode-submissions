class Solution:
    def transpose(self, matrix: List[List[int]]) -> List[List[int]]:
        newRows, newCols = len(matrix[0]), len(matrix)
        res = []
        for i in range(newRows):
            row = []
            for j in range(newCols):
                oldRow = matrix[j]
                row.append(oldRow[i])
            res.append(row)
        
        return res