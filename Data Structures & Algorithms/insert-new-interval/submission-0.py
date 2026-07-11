class Solution:
    def insert(self, intervals: List[List[int]], newInterval: List[int]) -> List[List[int]]:
        res = []

        for i, interval in enumerate(intervals):
            i_s, i_e = interval
            ni_s, ni_e = newInterval

            if ni_e < i_s:
                # no conflict found, append the new interval and the rest
                res.append(newInterval)
                return res + intervals[i:]
            elif ni_s > i_e:
                # append the current interval
                res.append(interval)
            else:
                # conflict found
                # create a new interval and continue checking
                newInterval = [min(i_s, ni_s), max(i_e, ni_e)]

        res.append(newInterval)
        return res