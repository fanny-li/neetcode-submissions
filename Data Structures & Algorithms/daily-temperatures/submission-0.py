class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        # monotonic decreasing stack, so if the top of stack is greater than new number, pop it 
        stack = []
        res = [0] * len(temperatures)

        for i, val in enumerate(temperatures):
            while stack and temperatures[stack[-1]] < val: 
                popped = stack.pop()
                res[popped] = i - popped
            stack.append(i)

        return res