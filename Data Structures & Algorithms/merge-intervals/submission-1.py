class Solution:
    def merge(self, intervals: List[List[int]]) -> List[List[int]]:
        """ TC: O(nlog(n)) SC: O(n) """
        if len(intervals) <= 1:
            return intervals

        # Sort the intervals based on the start 
        intervals.sort(key = lambda interval: interval[0])

        res = [intervals[0]]

        for i in range(1, len(intervals)):
            prev = res[-1]
            curr = intervals[i]

            if curr[0] <= prev[1]:
                # need to remove the last added value
                # form a new interval and add it to the res
                res.pop()
                new_interval = [prev[0], max(prev[1], curr[1])]
                res.append(new_interval)
            else:
                res.append(curr)
        
        return res
