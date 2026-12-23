class Solution:
    def spiralOrder(self, matrix: list[list[int]]) -> list[int]:
        ans = []
        l , u = 0, 0
        d, r = len(matrix) - 1 , len(matrix[0]) - 1
        while u <= d and l <= r:
            for i in range(l, r + 1):
                ans.append(matrix[u][i])
            u += 1
            for i in range(u, d + 1):
                ans.append(matrix[i][r])
            r -= 1
            if u <= d:
                for i in range(r, l - 1, -1):
                    ans.append(matrix[d][i])
                d -= 1
            if l <= r:
                for i in range(d, u - 1, -1):
                    ans.append(matrix[i][l])
                l += 1
        return ans

