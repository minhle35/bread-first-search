from collections import defaultdict, deque
from typing import List


class Solution:
    def canVisitAllRooms(self, rooms: List[List[int]]) -> bool:
        graph = defaultdict(list)

        for graph_key in range(len(rooms)):
            if len(rooms[graph_key]) == 0 or not isinstance(rooms[graph_key], list):
                graph[graph_key].append(None)
                continue
            for keys in rooms[graph_key]:
                graph[graph_key].append(keys)

        queue = deque([0])
        has_found = False
        visited = set([0])
        n = len(rooms)
        while queue:
            room_ind = queue.popleft()
            for neighbor in graph[room_ind]:
                if len(visited) == n:
                    return True
                if neighbor not in visited:
                    queue.append(neighbor)
                    visited.add(neighbor)

        return has_found
