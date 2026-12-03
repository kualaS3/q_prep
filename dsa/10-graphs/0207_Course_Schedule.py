from collections import defaultdict

class Solution:
    def canFinish(self, numCourses: int, prerequisites: list[list[int]]) -> bool:
        g = defaultdict(list)
        for a,b in prerequisites:
            g[a].append(b)
        s = [0] * numCourses # 0:unvisited, 1: currpath, 2:cleared

        def dfs(course):
            if s[course] == 1:
                return False
            if s[course] == 2:
                return True
            s[course] = 1
            for prereq in g[course]:
                if not dfs(prereq):
                    return False
            s[course] = 2
            return True
        for c in range(numCourses):
            if not dfs(c):
                return False
        return True
