class Solution:
    def leastInterval(self, tasks: List[str], n: int) -> int:
        # create an array that has frequency of each task
        maxHeap = [-cnt for cnt in Counter(tasks).values()]
        # heapify the array, since it is -ve it would be max heap
        heapq.heapify(maxHeap)
        # create a queue
        q = deque()
        # initialize the time
        time = 0

        while maxHeap or q:
            time += 1
            if maxHeap:
                count = 1 + heapq.heappop(maxHeap)
                if count:
                    q.append([count, time + n])
            if q and q[0][1] == time:
                heapq.heappush(maxHeap, q.popleft()[0])
        
        return time