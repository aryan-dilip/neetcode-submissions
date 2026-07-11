class Solution:
    def insert(self, intervals: List[List[int]], newInterval: List[int]) -> List[List[int]]:
        retval = []

        for i in range(len(intervals)):
            curr_interval = intervals[i]

            # check if new_inteval comes before curr_interval
            if newInterval[1] < curr_interval[0]:
                retval.append(newInterval)
                retval = retval + intervals[i:]
                return retval
                
            # otherwise, check if new_interval comes after curr_interval
            if curr_interval[1] < newInterval[0]:
                retval.append(curr_interval)

            # otherwise intervals are overlapping, merge and form new interval
            else:
                newInterval = [
                    min(curr_interval[0], newInterval[0]),
                    max(curr_interval[1], newInterval[1])
                ]
            
        retval.append(newInterval)
        
        return retval