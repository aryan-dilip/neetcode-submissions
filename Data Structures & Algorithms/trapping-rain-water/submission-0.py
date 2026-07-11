class Solution:
    def trap(self, height: List[int]) -> int:
        if len(height) == 0:
            return 0

        # and improvement can be done by computing the maxL and maxR at each stage
        # and then if maxL <= maxR, we compute the min height on left
        # else we compute the min height on right
        maxL = height[0]
        maxR = height[-1]
        left, right = 0, len(height) - 1
        res = 0
        while left < right:
            if maxL <= maxR:
                left += 1
                maxL = max(maxL, height[left])
                res += maxL - height[left]
            else:
                right -= 1
                maxR = max(maxR, height[right])
                res += maxR - height[right]

        return res

        