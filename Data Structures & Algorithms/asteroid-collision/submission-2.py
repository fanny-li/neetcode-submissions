class Solution:
    def asteroidCollision(self, asteroids: List[int]) -> List[int]:
        stack = []

        for item in asteroids: 
            alive = True # keep track on if the incoming asteroid is still alive
            while alive and stack and stack[-1] > 0 and item < 0: # right moving meets incoming left moving
                asteroid = stack[-1]
                if asteroid < -item: # if incoming greater, pop right and push incoming
                    stack.pop()
                elif asteroid == -item: # if equal, pop right and nothing gets added
                    stack.pop()
                    alive = False
                else:
                    alive = False 
            
            if alive: 
                stack.append(item)

                

        return stack