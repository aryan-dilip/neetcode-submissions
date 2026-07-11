class NumMatrix:
    # I wonder if this can be done using the same approach as the NumArray
    def __init__(self, matrix: list[list[int]]):
        self.row = len(matrix)
        self.col = len(matrix[0])

        self.prefix: list[list[int]] = []

        for row in matrix:
            prefix_row = []
            total = 0
            for num in row:
                total += num
                prefix_row.append(total)
            self.prefix.append(prefix_row)

    def _sum_prefix(self, prefix: list[int], left: int, right: int):
        if right < left:
            return -1

        right_sum = prefix[right] if right <= len(prefix) - 1 else 0
        left_sum = prefix[left - 1] if left - 1 >= 0 else 0
        return right_sum - left_sum

    def sumRegion(self, row1: int, col1: int, row2: int, col2: int) -> int:
        retval = 0
        for i in range(row1, row2 + 1):
            prefix = self.prefix[i]
            retval += self._sum_prefix(prefix, col1, col2)

        return retval

        


# Your NumMatrix object will be instantiated and called as such:
# obj = NumMatrix(matrix)
# param_1 = obj.sumRegion(row1,col1,row2,col2)