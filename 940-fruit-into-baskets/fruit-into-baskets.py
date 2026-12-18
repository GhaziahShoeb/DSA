class Solution:
    def totalFruit(self, fruits: list[int]) -> int:
        left = 0
        maxlen = 0
        freq = {}

        for right in range(len(fruits)):
            if fruits[right] not in freq:
                freq[fruits[right]] = 1
            else:
                freq[fruits[right]] += 1

            while len(freq) > 2:
                freq[fruits[left]] -= 1

                if freq[fruits[left]] == 0:
                    freq.pop(fruits[left])
                left += 1
            if len(freq) <= 2:
                length = right - left + 1

                if maxlen < length :
                    maxlen = length
        return maxlen
        