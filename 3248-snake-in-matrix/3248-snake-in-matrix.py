class Solution:
    def finalPositionOfSnake(self, n, commands):
        r = 0
        c = 0
        for x in commands:
            if x == "UP":
                r -= 1
            elif x == "DOWN":
                r += 1
            elif x == "LEFT":
                c -= 1
            else:
                c += 1
        return r * n + c
        
        