class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        
        # edge cases - length of strs = 1 return that 
        # length of str has to be equal 
        # hash table of strings already looped through and can find from that using O(1) 
        # for str in strs if str . sorted is not in hash table, add to hash table but sorted is O(nlogn)
        # else add it as value to the hash table 

        traversed = {} 

        if len(strs) == 1: 
            return [strs]

        for str in strs: 
            sorted_str = "".join(sorted(str))
            if sorted_str not in traversed: 
                traversed[sorted_str] = [str]
            else: 
                traversed[sorted_str].append(str)
        
        return list(traversed.values())
