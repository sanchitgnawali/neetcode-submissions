class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        minHeap = []
        res = []

        # calculate the distance
        for point in points:
            x, y = point
            distance = x**2 + y**2
            minHeap.append([distance, x, y])

        # heapify min heap
        heapq.heapify(minHeap)

        while k > 0:
            distance, x, y = heapq.heappop(minHeap)
            res.append([x, y])
            k -= 1

        return res

            
