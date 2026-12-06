class Solution:
    def lastStoneWeight(self, stones: List[int]) -> int:
        heap = []

        for s in stones:
            heap.append(-s)

        heapq.heapify(heap)


        while len(heap) > 1:
            stone1 = -(heapq.heappop(heap))
            stone2 = -(heapq.heappop(heap))


            if stone1 == stone2:
                continue

            if stone1 > stone2:
                stone1 -= stone2
                heapq.heappush(heap, -stone1)


        return -heap[0] if len(heap) == 1 else 0


            

