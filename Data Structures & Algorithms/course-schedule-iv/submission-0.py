class Solution:
    def checkIfPrerequisite(self, numCourses: int, prerequisites: List[List[int]], queries: List[List[int]]) -> List[bool]:
        incoming = [0] * numCourses
        outgoing = [set() for _ in range(numCourses)]
        dependencies = [set() for _ in range(numCourses)]

        for pre, course in prerequisites:
            incoming[course] += 1
            outgoing[pre].add(course)

        queue = deque([course for course in range(numCourses) if incoming[course] == 0])
        while queue:
            curr_course = queue.popleft()
            for dependant in outgoing[curr_course]:
                # delete connection
                incoming[dependant] -= 1
                dependencies[dependant].add(curr_course)
                # add dependencies of curr course
                dependencies[dependant].update(dependencies[curr_course])

                if incoming[dependant] == 0:
                    queue.append(dependant)

        retval = []
        for pre, course in queries:
            retval.append(pre in dependencies[course])

        return retval