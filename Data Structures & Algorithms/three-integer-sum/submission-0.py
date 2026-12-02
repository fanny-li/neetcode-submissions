class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        
        found_pairs = []
        sorted_nums = sorted(nums)

        j, k = 0, 0

        for i in range(len(sorted_nums)):
            pair_sum = sorted_nums[i] * -1
            j = i + 1
            k = len(sorted_nums) - 1

            while j < k: 
                curr_sum = sorted_nums[j] + sorted_nums[k]
                if curr_sum == pair_sum:
                    triplet = [sorted_nums[i], sorted_nums[j], sorted_nums[k]]
                    if triplet not in found_pairs: 
                        found_pairs.append(triplet)
                    j += 1
                    k -= 1
                elif curr_sum > pair_sum:
                    k -= 1
                else: 
                    j += 1
        
        return found_pairs