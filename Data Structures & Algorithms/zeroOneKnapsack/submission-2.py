class Solution:
    def maximumProfit(self, profit: List[int], weight: List[int], capacity: int) -> int:
        """TC: O(N * M) SC: O(M)"""
        N, M = len(profit), capacity
        # N denotes number of items
        # M denotes total weight available

        # the additional 0th index means when we have no weight available
        # will be useful if we are trying to take the current item
        # and we need to identify what was the maximum value when we had curr cap - weight[i]
        # capacity (which could be 0)

        prev, curr = [0] * (M + 1), [0] * (M + 1)
        # setup the initial row
        for cap in range(1, M + 1):
            if weight[0] <= cap:
                # max profit we can include with the first item only
                prev[cap] = profit[0]

        # Iterate through the rest of the items
        for i in range(1, N):
            for cap in range(1, M + 1):
                # max profit if we skip the curr one
                skip = prev[cap]
                # max profit if we include the curr one
                #   = profit[i] + max_profit when capacity was cap - weight[i]
                include = 0
                if weight[i] <= cap:
                    include = profit[i] + prev[cap - weight[i]]
                
                curr[cap] = max(include, skip)

            # set prev -> curr for next item
            prev, curr = curr, prev

        # since every iteration we move the last computed profit to prev
        # at the end of the loop, our profit will be in prev
        return prev[M]