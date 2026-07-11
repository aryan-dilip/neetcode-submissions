import heapq

class Solution:
    def lastStoneWeight(self, weights: List[int]) -> int:
        # Objective: return the last stone's weight after smashing the top tow
        # This could be done using max heap where we try to pop the two max stones
        # If the weight is equal, remove both, else add the positive diff back to heap
        # Loop Break Condition: if len(weights) <= 1: return 0 if none in list, return weights[0] if present

        # since there is no heapq.heapify_max() for python version < 3.14, we need to invert the weights
        weights = [-1 * x for x in weights]

        heapq.heapify(weights)

        while len(weights) > 1:
            # get the two heaviest stone
            s1 = heapq.heappop(weights)
            s2 = heapq.heappop(weights)

            if s1 == s2:
                continue

            heapq.heappush(weights, -1 * abs(s1 - s2))

        if len(weights) < 1:
            return 0

        return -1 * weights[0]
