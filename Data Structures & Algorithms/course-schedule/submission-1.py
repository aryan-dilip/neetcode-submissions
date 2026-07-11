class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        prerequisite_list = {course: [] for course in range(numCourses)}
        for course, prerequisite in prerequisites:
            prerequisite_list[course].append(prerequisite)

        studied = set()

        def can_study(course):
            if course in studied:
                return False
            if not prerequisite_list[course]:
                return True
            studied.add(course)
            for prerequisite in prerequisite_list[course]:
                if not can_study(prerequisite):
                    return False
            studied.remove(course)
            return True

        for course in range(numCourses):
            if not can_study(course):
                return False
        return True
