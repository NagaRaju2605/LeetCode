class Solution:
    def maxChunksToSorted(self, arr: list[int]) -> int:
        count = 0
        maximum = 0
        for i in range(len(arr)):
            maximum = max(maximum, arr[i])
            if maximum == i:
                count += 1
        return count
        




        

   

        
            

        