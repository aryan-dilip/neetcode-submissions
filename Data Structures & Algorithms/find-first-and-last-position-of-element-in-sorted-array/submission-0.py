class Solution:
    def searchRange(self, nums: List[int], target: int) -> List[int]:
        N = len(nums)
        
        def binary_search(left_bias: bool):
            left = 0
            right = N - 1
            target_index = -1

            while left <= right:
                mid = (left + right) // 2
                if nums[mid] > target:
                    right = mid - 1
                elif nums[mid] < target:
                    left = mid + 1
                else:
                    target_index = mid
                    # continue to explore based on bias
                    if left_bias:
                        right = mid - 1
                    else:
                        left = mid + 1
            
            return target_index

        left = binary_search(left_bias=True)
        right = binary_search(left_bias=False)

        return [left, right]
