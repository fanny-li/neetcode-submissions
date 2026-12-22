class Solution:
    def minWindow(self, s: str, t: str) -> str:
        window = float("infinity")
        freqT = {}
        freqS = {}
        minStart = 0
        l = 0

        for char in t: # O(m)
            freqT[char] = 1 + freqT.get(char, 0)

        have, need = 0, len(freqT)

        for r, c in enumerate(s): # O(n)
            freqS[c] = 1 + freqS.get(c, 0)
            if c in freqT and freqS[c] == freqT[c]:
                have += 1
            
            while have == need: # valid freq, shrink window
                if r - l + 1 < window: 
                    window = r - l + 1
                    minStart = l
                freqS[s[l]] = freqS.get(s[l], 0) - 1
                if s[l] in freqT and freqS[s[l]] < freqT[s[l]]:
                    have -=1
                l += 1
                

        return s[minStart: minStart + window] if window != float('infinity') else ""

            



