class Solution:
    def twoSum(self, numbers: list[int], target: int) -> list[int]:
        seen = {}
        for i in range(len(numbers)):
            compliment = target - numbers[i] # find compliment to search 
            if compliment in seen: # check in dict 
                return [seen[compliment]+ 1 , i + 1]
            else: # store it 
                seen[numbers[i]] = i


        