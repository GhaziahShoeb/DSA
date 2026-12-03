class Solution:
    def longestPalindrome(self, s: str) -> int:
        length = 0
        if len(s) == 1:
            return 1
        freq = {}
        for ch in s:
            freq[ch] = freq.get(ch , 0) + 1
        odd_found = False
        for count in freq.values():
            if count % 2 ==0:
                length = length + count 
            else:
                length =length +  (count - 1)
                if not odd_found:# still false
                    length += 1
                    odd_found = True

        return length


        