class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        cur_math = []

        for x,y in points:

            m = math.sqrt(x**2 + y**2)

            cur_math.append((m, [x,y]))


        heapq.heapify(cur_math)
        print(cur_math)

        res = []

        while k != 0:
            res.append(heapq.heappop(cur_math)[1])
            k-=1

        return res