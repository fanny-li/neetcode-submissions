class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        window = 0
        freq = {}
        l = 0
        maxFreq = 0

        for r in range(len(s)):
            freq[s[r]] = 1 + freq.get(s[r], 0)
            maxFreq = max(maxFreq, freq[s[r]])
            windowLength = r - l + 1
            replacements = windowLength - maxFreq
            
            if replacements > k: 
                removeChar = s[l]
                freq[removeChar] -= 1
                l += 1
            window = max(window, r - l + 1)
        
        return window