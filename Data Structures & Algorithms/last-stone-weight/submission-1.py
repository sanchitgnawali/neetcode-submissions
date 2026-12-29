class Solution:
    def lastStoneWeight(self, stones: List[int]) -> int:
        heap = []
        
        # create a heap out of given stones
        for stone in stones:
            heapq.heappush(heap, -stone)
        
        while len(heap) > 1:
            firstStone = -heapq.heappop(heap)
            secondStone = -heapq.heappop(heap)

            rem = firstStone - secondStone

            if rem > 0:
                heapq.heappush(heap, -rem)

        return -heap[0] if len(heap) == 1 else 0

            
