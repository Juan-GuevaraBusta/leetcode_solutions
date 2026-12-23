class Solution:
    def setZeroes(self, matrix: List[List[int]]) -> None:
        """
        Do not return anything, modify matrix in-place instead.
        """
        nset = set()
        for i in range(len(matrix)):
            for j in range(len(matrix[i])):
                if matrix[i][j] == 0:
                    nset.add((i,j))
        for r,c in nset:
            matrix[r] = [0] * len(matrix[0])
            for i in range(len(matrix)):
                matrix[i][c] = 0
