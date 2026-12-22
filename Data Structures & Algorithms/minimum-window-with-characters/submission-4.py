class Solution:
    def minWindow(self, s: str, t: str) -> str:
        window = float("infinity")
        freqT = {}
        freqS = {}
        minStart = 0
        l, r = 0, 0

        for char in t: # O(m)
            freqT[char] = 1 + freqT.get(char, 0)

        for r in range(len(s)): # O(n)
            freqS[s[r]] = 1 + freqS.get(s[r], 0)

            while self.checkIfValid(freqS, freqT): # O(k)
                if r - l + 1 < window: 
                    window = r - l + 1
                    minStart = l
                freqS[s[l]] = freqS.get(s[l], 0) - 1
                l += 1
                

        return s[minStart: minStart + window] if window != float('infinity') else ""

            # while the freqT still exists within substr, move l - else set to min(window)
            # else, more r pointer to increase window size

    def checkIfValid(self, freqS: dict[str, int], freqT: dict[str, int]) -> bool: 
        for k,v in freqT.items():
            if k not in freqS: 
                return False
            elif freqS[k] < v:
                return False
        
        return True
            



