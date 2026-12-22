class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        heap = []
        res = []

        for point in points: 
            d = math.sqrt(math.pow(point[0], 2) + math.pow(point[1], 2))
            heapq.heappush(heap, [d, point])
        
        for i in range(k):
            res.append(heapq.heappop(heap)[1])
        
        return res