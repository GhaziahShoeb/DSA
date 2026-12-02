class Solution:
    def numberOfSteps(self, num: int) -> int:
        count = 0
        while num:
            
            if num % 2 == 0:
                num = num // 2
                count += 1
                
            elif num % 2 != 0:
                num = num - 1
                count += 1
        return count