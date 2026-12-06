from collections import defaultdict

class Solution(object):
    def validArrangement(self, pairs):

        graph = defaultdict(list)
        indegree = defaultdict(int)
        outdegree = defaultdict(int)

        for start, end in pairs:
            graph[start].append(end)
            outdegree[start] += 1
            indegree[end] += 1

        start_node = pairs[0][0]

        for node in outdegree:
            if outdegree[node] - indegree[node] == 1:
                start_node = node
                break

        stack = [start_node]
        path = []

        while stack:
            node = stack[-1]

            if graph[node]:
                next_node = graph[node].pop()
                stack.append(next_node)
            else:
                path.append(stack.pop())

        path.reverse()

        result = []

        for i in range(len(path) - 1):
            result.append([path[i], path[i + 1]])

        return result