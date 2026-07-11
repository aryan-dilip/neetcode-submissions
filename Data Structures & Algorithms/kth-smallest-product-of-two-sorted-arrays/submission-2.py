class Solution:
    def kthSmallestProduct(self, nums1: List[int], nums2: List[int], k: int) -> int:
        N1, N2 = len(nums1), len(nums2)
        np1, np2 = N1, N2

        for i in range(N1):
            if nums1[i] > 0:
                np1 = i
                break

        for j in range(N2):
            if nums2[j] > 0:
                np2 = j
                break

        def values_left(max_product):
            """ Returns the number of multiplications whose value <= max_product """
            res = 0

            # negative products -nums1 * nums2
            # 0...(np1 - 1)  * (np2...N2)
            i, j = 0, np2
            while i < np1 and j < N2:
                if nums1[i] * nums2[j] > max_product:
                    j += 1
                else:
                    res += (N2 - j)
                    i += 1

            # negative product nums1 * - nums2
            i, j = np1, 0
            while i < N1 and j < np2:
                if nums1[i] * nums2[j] > max_product:
                    i += 1
                else:
                    res += (N1 - i)
                    j += 1

            # positive product -nums1 * -nums2
            i, j = 0, np2 - 1
            while i < np1 and j >= 0:
                if nums1[i] * nums2[j] > max_product:
                    i += 1
                else:
                    res += (np1 - i)
                    j -= 1

            # positive product nums1 * nums2
            i, j = np1, N2 - 1
            while i < N1 and j >= np2:
                if nums1[i] * nums2[j] > max_product:
                    j -= 1
                else:
                    res += (j - np2 + 1)
                    i += 1

            return res
            

        left, right = -10 ** 10, 10 ** 10
        ans = 0
        while left <= right:
            mid = (left + right) // 2

            count = values_left(mid)

            if count < k:
                left = mid + 1
            elif count >= k:
                ans = mid
                right = mid - 1

        return ans