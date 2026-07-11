class Solution:
    def multiply(self, mat1: List[List[int]], mat2: List[List[int]]) -> List[List[int]]:
        retval = []
        # We need to multiple mat1 X mat2
        # this can be done by iterating through each row in mat1 and then each col in mat2
        for row in range(len(mat1)):
            dim = len(mat1[row])
            row_retval = []
            for col in range(len(mat2[0])):
                compute = 0
                for i in range(dim):
                    num1 = mat1[row][i]
                    num2 = mat2[i][col]
                    compute += num1 * num2

                row_retval.append(compute)
            retval.append(row_retval)

        return retval