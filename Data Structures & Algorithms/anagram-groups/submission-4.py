class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        allFreq = defaultdict()

        for s in strs:
            freq = [0] * 26
            for char in s: 
                index = ord(char) - 97
                freq[index] += 1
            freq = tuple(freq)
            if freq in allFreq:
                allFreq[freq].append(s)
            else:
                allFreq[freq] = [s]
        
        return list(allFreq.values())