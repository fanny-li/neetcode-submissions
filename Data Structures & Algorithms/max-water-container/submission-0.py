class Solution:
    def maxArea(self, heights: List[int]) -> int:
        area = 0
        i, j = 0, len(heights) - 1

        while i < j: 
            width = j - i
            height = min(heights[i], heights[j])
            curArea = height * width
            area = max(area, curArea)

            if heights[i] > heights[j]:
                j -= 1
            else:
                i += 1
        return area