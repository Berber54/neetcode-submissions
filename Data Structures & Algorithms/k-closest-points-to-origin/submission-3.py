class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        for i, point in enumerate(points):
            x, y = point[0], point[1]
            points[i] = (math.sqrt(x ** 2 + y ** 2), [x, y])
        heapq.heapify(points)
        return [heapq.heappop(points)[1] for _ in range(k)]