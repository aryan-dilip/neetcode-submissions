class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        # This can also be done with two pointers where left and right
        # are instantiated at the leftmost and rightmost points
        # During each iteration we can check if they compute to the target
        # if yes, return, if less, increase the left pointer else decrease
        # the right pointer

        retval = [-1, -1]
        left, right = 0, len(numbers) - 1
        while left < right:
            if numbers[left] + numbers[right] == target:
                retval = [left + 1, right + 1]
                break

            if numbers[left] + numbers[right] < target:
                left += 1
            else:
                right -= 1

        return retval

        