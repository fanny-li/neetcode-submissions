class Solution:
    def leastInterval(self, tasks: List[str], n: int) -> int:
        
        # grab frequencies of each task
        # maintain a max heap of frequencies
        # for i in range n, we can pop the task from the heap to add to count, and subtract the num of frequencies
        # if no heap, add to count (idle time)
        # after loop is done, we add back the popped elements to the heap that aren't freq of 0
        # the popped elements add to a holding queue, so we know to push them back onto the heap 

        count = 0
        queue = deque()

        freq = list(Counter(tasks).values())
        heapq.heapify_max(freq)

        while freq: 
            for _ in range(n + 1):
                if freq:
                    task = heapq.heappop_max(freq)
                    task -= 1
                    if task > 0: 
                        queue.append(task)
                count += 1
                if not freq and not queue: 
                    break

            for _ in range(len(queue)):
                heapq.heappush_max(freq, queue.popleft())
        
        return count