class Solution:
    def findClosestElements(self, arr: List[int], k: int, x: int) -> List[int]:
        closest_index = 0
        for i in range(len(arr)):
            if abs(arr[i] - x) < abs(arr[closest_index] - x):
                closest_index = i

        left = closest_index - 1
        right = closest_index + 1
        res = [arr[closest_index]]
        while len(res) < k:
            if left >= 0 and right < len(arr):
                if abs(x - arr[left]) <= abs(x - arr[right]):
                    res.append(arr[left])
                    left -= 1
                else:
                    res.append(arr[right])
                    right += 1
            elif left >= 0:
                res.append(arr[left])
                left -= 1
            else:
                res.append(arr[right])
                right += 1

        return sorted(res)