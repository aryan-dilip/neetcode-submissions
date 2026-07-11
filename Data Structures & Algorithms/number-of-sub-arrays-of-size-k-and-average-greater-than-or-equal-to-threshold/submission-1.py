class Solution:
    def numOfSubarrays(self, arr: List[int], k: int, threshold: int) -> int:
        L, R = 0, k
        retval, curr_sum = 0, 0

        for i in range(k):
            curr_sum += arr[i]

        if curr_sum/k >= threshold:
            retval += 1

        for R in range(k, len(arr)):
            curr_sum = curr_sum - arr[L] + arr[R]
            L += 1
            if curr_sum/k >= threshold:
                retval += 1

        return retval

