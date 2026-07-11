class Solution:
    def canSeePersonsCount(self, heights: List[int]) -> List[int]:
        N = len(heights)
        res = [0] * N
        # monotonic decresaing stack
        stack = []

        for i in range(N - 1, -1, -1):
            user_height = heights[i]
            visible_people = 0

            while stack and stack[-1] < user_height:
                visible_people += 1
                stack.pop()
            
            # check if there are still people in stack
            if stack:
                visible_people += 1

            # add the user to the stack
            stack.append(user_height)
            res[i] = visible_people

        return res