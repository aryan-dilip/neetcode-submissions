class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        # double binary search
        # first find middle row
        # then check if row[0] <= target <= row[end]
        # if yes -> binary search inside the row

        # if not
        #   target < row[0] -> look at left 
        #   target > row[end] -> look at right

        ml = 0
        mr = len(matrix) - 1

        while ml <= mr:
            mm = ml + (mr - ml) // 2
            cols = len(matrix[mm])

            if matrix[mm][0] <= target and target <= matrix[mm][cols - 1]:
                # target is in this row
                return self.binary_search(matrix[mm], target)

            if target < matrix[mm][0]:
                mr = mm - 1
            else:
                ml = mm + 1

        return False

    def binary_search(self, row: List[int], target: int) -> bool:
        l = 0
        r = len(row) - 1

        while l <= r:
            m = l + (r - l) // 2
            
            if target == row[m]:
                return True
            
            if target < row[m]:
                r = m - 1
            else:
                l = m + 1

        return False
