class Solution:
    def maxArea(self, heights: List[int]) -> int:
        # For this we can start with two pointers left and right
        # At each point, we calculate the area and assign max value
        # We then compare the height of both and increment/decrement the pointer
        # based on the smaller height
        if len(heights) == 0:
            return 0

        left = 0
        right = len(heights) - 1
        max_area = 0
        while left < right:
            curr_area = (right - left) * min(heights[left], heights[right])
            max_area = max(max_area, curr_area)
            if heights[left] <= heights[right]:
                left += 1
            else:
                right -= 1

        return max_area
        