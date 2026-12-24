class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        graph = {}
        for course, pre in prerequisites:
            if course not in graph:
                graph[course] = []
            graph[course].append(pre)
        visiting = set()
        def dfs (course):
            if course in visiting:
                return False
            if course not in graph:
                return True
            visiting.add(course)
            for pre in graph[course]:
                if not dfs(pre):
                    return False
            visiting.remove(course)
            graph[course] = []
            return True
        for i in range(numCourses):
            if not dfs(i):
                return False
        return True