class Solution:
    def diagonalSort(self, mat):
        m, n = len(mat), len(mat[0])

        for i in range(m):
            for j in range(n):
                arr = []
                x, y = i, j

                while x < m and y < n:
                    arr.append(mat[x][y])
                    x += 1
                    y += 1

                arr.sort()

                x, y = i, j
                for val in arr:
                    mat[x][y] = val
                    x += 1
                    y += 1

        return mat