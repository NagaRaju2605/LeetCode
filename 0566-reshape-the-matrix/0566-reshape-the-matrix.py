class Solution:
    def matrixReshape(self, mat, r, c):
        temp = []
        for row in mat:
            for x in row:
                temp.append(x)

        if len(temp) != r * c:
            return mat

        ans = []
        for i in range(r):
            ans.append(temp[i*c:(i+1)*c])

        return ans