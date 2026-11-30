class Solution:
    def lastStoneWeight(self, stones: List[int]) -> int:
        heapq.heapify_max(stones)
        
        while len(stones) > 1:
            heavy = heapq.heappop_max(stones)
            light = heapq.heappop_max(stones)
            if heavy != light:
                heapq.heappush_max(stones, heavy - light)

        return stones[0] if stones else 0