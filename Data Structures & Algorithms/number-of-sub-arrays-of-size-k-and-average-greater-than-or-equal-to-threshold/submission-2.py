class Solution:
    def numOfSubarrays(self, arr: List[int], k: int, threshold: int) -> int:
        N = len(arr)

        if N < k or k == 0:
            return 0

        res = 0

        # 1. iterate through the first k values and get the average
        window_sum = sum(arr[:k])

        # 2. ensure the first window is accounted for in res
        if window_sum / k >= threshold:
            res += 1

        left = 0
        for right in range(k, N):
            # remove left from sum
            # add right to sum
            window_sum = window_sum + arr[right] - arr[left]
            # increment left
            left += 1
            # compute new average
            if window_sum / k >= threshold:
                # update res
                res += 1

        return res

