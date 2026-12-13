class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        length = 0
        window = {}

        l = 0

        for r in range(len(s)):
            if s[r] in window: 
                l = max(l, window[s[r]] + 1)
            window[s[r]] = r
            length = max(length, r - l + 1)         
        
        return length