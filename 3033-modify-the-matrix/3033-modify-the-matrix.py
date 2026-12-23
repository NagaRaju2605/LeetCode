class Solution:
    def modifiedMatrix(self, matrix):
        for j in range(len(matrix[0])):
            max_val = max(matrix[i][j] for i in range(len(matrix)))

            for i in range(len(matrix)):
                if matrix[i][j] == -1:
                    matrix[i][j] = max_val

        return matrix