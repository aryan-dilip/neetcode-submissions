import collections


class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        # Build a graph
        adj = collections.defaultdict(list)
        for course, required_course in prerequisites:
            adj[course].append(required_course)

        # adj will look like the following:
        # course -> list of required course (prerequisites)

        studied = set() # courses already been covered
        trying_to_study = set() # courses we are taking currently

        def study_course(course: int) -> bool:
            """ Returns false if there is cycle and course cannot be finished, True otherwise """
            # check if there is a cycle dependency between courses
            if course in trying_to_study:
                return False
            elif course in studied:
                return True

            trying_to_study.add(course)

            # go through the required courses and try to study them first
            for required_course in adj[course]:
                if not study_course(required_course):
                    return False
            
            studied.add(course)
            trying_to_study.remove(course)
            return True

        for course in range(numCourses):
            if not study_course(course):
                return False
        
        return True