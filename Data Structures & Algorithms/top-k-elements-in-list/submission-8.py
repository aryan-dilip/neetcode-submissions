import heapq


class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        count_nums = Counter(nums)

        freq = []

        for key, val in count_nums.items():
            heapq.heappush(freq, (-val, key))

        res = []
        while k > 0:
            res.append(heapq.heappop(freq)[1])
            k -= 1

        return res

        

