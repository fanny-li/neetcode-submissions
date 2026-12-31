class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        # sort array in reverse order
        pair = list(zip(position, speed))
        arr = sorted(pair, reverse = True)
        stack = []
        
        for pos, speed in arr: 
            t = (target - pos) / speed
            if stack and stack[-1] >= t: 
                continue
            else:
                stack.append(t)
        
        return len(stack)