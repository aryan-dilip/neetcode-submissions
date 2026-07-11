from collections import defaultdict, deque


class Solution:
    def findOrder(self, numCourses: int, prerequisites: List[List[int]]) -> List[int]:
        incoming = [0] * numCourses
        outgoing = defaultdict(list)

        for crs, pre in prerequisites:
            # crs <- pre
            incoming[crs] += 1
            outgoing[pre].append(crs)

        queue = deque([crs for crs in range(numCourses) if incoming[crs] == 0])

        res = []
        while queue:
            course = queue.popleft()
            # add course to the oredered result
            res.append(course)

            # iterate through course's outgoing
            for dependant in outgoing[course]:
                # reduce incoming by 1
                incoming[dependant] -= 1

                # add dependant if incoming is 0
                if incoming[dependant] == 0:
                    queue.append(dependant)

        if len(res) != numCourses:
            # cycle present
            return []

        return res
