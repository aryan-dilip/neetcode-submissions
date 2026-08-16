class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        N = len(nums)
        count = Counter(nums)

        freq = [[] for _ in range(N + 1)]

        for num, c in count.items():
            freq[c].append(num)

        res = []
        for i in range(N, -1, -1):
            items = freq[i]

            if len(items) > k:
                res.extend(items[:k])
            else:
                res.extend(items)


            k -= len(items)

            if k <= 0:
                break

        return res
        