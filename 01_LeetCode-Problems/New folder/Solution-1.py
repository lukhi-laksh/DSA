"""
Sort Items by Groups Respecting Dependencies

"""
class Solution(object):
    def sortItems(self, n, m, group, beforeItems):

        groups = [[] for _ in range(m)]
        next_group = m

        for item in range(n):
            if group[item] == -1:
                group[item] = next_group
                next_group += 1
                groups.append([])
            groups[group[item]].append(item)

        group_deps = [set() for _ in range(len(groups))]
        group_rev = [set() for _ in range(len(groups))]

        item_deps = [set() for _ in range(n)]
        item_rev = [set() for _ in range(n)]

        for item in range(n):
            for prev in beforeItems[item]:
                if group[item] == group[prev]:
                    item_deps[item].add(prev)
                    item_rev[prev].add(item)
                else:
                    group_deps[group[item]].add(group[prev])
                    group_rev[group[prev]].add(group[item])

        group_order = []
        queue = deque()
        processed = 0

        for group_id in range(len(group_deps)):
            if not group_deps[group_id]:
                queue.append(group_id)

        while queue:
            curr_group = queue.popleft()
            processed += 1
            group_order.append(curr_group)

            for next_group in group_rev[curr_group]:
                group_deps[next_group].remove(curr_group)
                if not group_deps[next_group]:
                    queue.append(next_group)

        if processed != len(groups):
            return []

        result = []

        for group_id in group_order:
            queue = deque()
            processed = 0

            for item in groups[group_id]:
                if not item_deps[item]:
                    queue.append(item)

            while queue:
                curr_item = queue.popleft()
                processed += 1
                result.append(curr_item)

                for next_item in item_rev[curr_item]:
                    item_deps[next_item].remove(curr_item)
                    if not item_deps[next_item]:
                        queue.append(next_item)

            if processed != len(groups[group_id]):
                return []

        return result

"""
Time Complexity: (O(n + E))
Space Complexity: (O(n + m + E))

"""