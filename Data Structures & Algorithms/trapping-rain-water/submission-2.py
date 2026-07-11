class Solution:
    def trap(self, height: List[int]) -> int:
        l_max, r_max = 0, 0
        left, right = [0] * len(height), [0] * len(height)

        for i in range(len(height)):
            if l_max - height[i] > 0:
                left[i] = l_max - height[i]
            
            l_max = max(l_max, height[i])

        for i in range(len(height) - 1, 0, -1):
            if r_max - height[i] > 0:
                right[i] = r_max - height[i]
            
            r_max = max(r_max, height[i])

        max_res = 0

        for i in range(len(left)):
            max_res += min(left[i], right[i])

        return max_res

        