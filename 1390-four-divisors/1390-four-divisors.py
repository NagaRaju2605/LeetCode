class Solution:
    def sumFourDivisors(self, nums: list[int]) -> int:
        result = 0
        for num in nums:
            count = 0
            total = 0
            for i in range(1, int(num ** 0.5) + 1):
                if num % i == 0:
                    j = num // i
                    count += 1
                    total += i
                    
                    if i != j:
                        count += 1
                        total += j
            if count == 4:
                result += total
        return result
      

        


        