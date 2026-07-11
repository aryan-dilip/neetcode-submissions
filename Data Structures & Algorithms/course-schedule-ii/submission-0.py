import collections


class Solution:
    def findOrder(self, numCourses: int, prerequisites: List[List[int]]) -> List[int]:
        """
        Analysis:
            TC: O(E + V) -> O(V^2)
            SC: O(E + V) -> O(V^2)
        """
        # [0, 1] [0, 2] -> in order to study course 0, we need to study course 1 and 2 (any order)
        # [1, 2, 0] -> course[i - 1] needs to be studied for course[i]
        # Topological Sort: In a directed acyclic graph: [root -> child nodes -> chid or child nodes]

        # Build the graph
        adj = collections.defaultdict(list)
        for course, required_course in prerequisites:
            adj[course].append(required_course)
        
        # adj[course0] -> list of all the required course to study course 0
        # When you cannot study all course: [0, 1] [1, 0]

        course_in_order = []
        studied = set()
        studying = set()

        def study_course(course: int):
            """returns false if cannot study, otherwise true"""
            if course in studying:
                # cyclic dependency between courses
                return False
            elif course in studied:
                return True

            studying.add(course)

            # go through the prerequisites of this course
            # and study those first
            for prerequisite_course in adj[course]:
                if not study_course(prerequisite_course):
                    return False

            studied.add(course)
            studying.remove(course)
            course_in_order.append(course)
            return True
        
        for course in range(numCourses):
            if not study_course(course):
                return []

        return course_in_order