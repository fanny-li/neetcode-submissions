class Solution:
    def isValid(self, s: str) -> bool:
        stack = deque()
        opening = ['(', '{', '[']
        closing = [')', '}', ']']

        for char in s: 
            if char in opening: 
                stack.append(char)
            elif char in closing: 
                if not stack: 
                    return False
                    
                pair = stack.pop()
                p = closing.index(char)
                if pair != opening[p]:
                    return False
        
        return True if not stack else False