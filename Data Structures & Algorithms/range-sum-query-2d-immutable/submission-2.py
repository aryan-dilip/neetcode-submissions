class NumMatrix:
    def __init__(self, matrix: list[list[int]]):
        self.prefix = []
        for i in range(len(matrix)):
            row_prefix = []
            total = 0
            for j in range(len(matrix[0])):
                total += matrix[i][j]
                row_prefix.append(total)
                if i > 0:
                    row_prefix[j] += self.prefix[i - 1][j]
            self.prefix.append(row_prefix)

    def sumRegion(self, row1: int, col1: int, row2: int, col2: int) -> int:
        # We need to do the following:
        # prefix[row2][col2] - prefix[row1][col2] - prefix[row2][col1] + prefix[row1][col1]

        total_sum = self.prefix[row2][col2]

        top_sum = self.prefix[row1 - 1][col2] if row1 - 1 >= 0 else 0
        left_sum = self.prefix[row2][col1 - 1] if col1 - 1 >= 0 else 0
        top_left_sum = (
            self.prefix[row1 - 1][col1 - 1] if row1 - 1 >= 0 and col1 - 1 >= 0 else 0
        )

        return total_sum - top_sum - left_sum + top_left_sum
