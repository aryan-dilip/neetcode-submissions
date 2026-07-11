class Solution:
    def merge(self, intervals: List[List[int]]) -> List[List[int]]:
        intervals.sort() # O(n(log(n)))
        output = [intervals[0]]

        for start, end in intervals[1:]: # O(n)
            last_window = output[-1]  # O(1)
            # O(1) operations below
            if start <= last_window[1]:
                # merge
                window_start = min(start, last_window[0])
                window_end = max(end, last_window[1])
                output.pop()
                output.append([window_start, window_end])
            else:
                output.append([start, end])

        return output

# T: O(n(log(n)))
# S: O(n)