from collections import defaultdict, deque
from typing import List


class Solution:
    def canVisitAllRooms_simple(self, rooms: List[List[int]]) -> bool:
        graph = defaultdict(list)

        for graph_key in range(len(rooms)):
            if len(rooms[graph_key]) == 0 or not isinstance(rooms[graph_key], list):
                graph[graph_key].append(None)
                continue
            for keys in rooms[graph_key]:
                graph[graph_key].append(keys)

        queue = deque([0])
        visited = set([0])
        n = len(rooms)
        while queue:
            room_ind = queue.popleft()
            for neighbor in graph[room_ind]:
                if len(visited) == n:
                    return True
                if neighbor and neighbor not in visited:
                    queue.append(neighbor)
                    visited.add(neighbor)

        return False

    def canVisitAllRooms(self, rooms: List[List[int]]) -> bool:
        q = deque([0])
        visited = set([0])
        while q:
            node = q.popleft()
            for key in rooms[node]:
                if key not in visited:
                    visited.add(key)
                    q.append(key)
        return len(visited) == len(rooms)


def check(label, rooms, expected):
    result = Solution().canVisitAllRooms(rooms)
    status = "PASS" if result == expected else "FAIL"
    print(f"[{status}] {label} → got={result}, expected={expected}")


if __name__ == "__main__":
    # Basic
    check("Test 1: linear chain 0→1→2→3", [[1], [2], [3], []], True)

    # Edge: single room — already in room 0, nothing else to visit
    check("Test 2: single room, no keys", [[]], True)

    # Edge: room 0 has all keys
    check("Test 3: room 0 has all keys", [[1, 2, 3], [], [], []], True)

    # Edge: one room unreachable — room 3 has no key anywhere
    check(
        "Test 4: room 3 unreachable", [[1, 2], [3], [], []], True
    )  # room 1 has key to 3 → all reachable

    check("Test 5: room 3 truly unreachable", [[1, 2], [], [], []], False)

    # Edge: room 0 empty, n > 1 — BFS starts but graph[0] has None → bug exposed
    check("Test 6: room 0 has no keys, n=2", [[], [0]], False)

    # Edge: duplicate keys — multiple rooms give key to room 2
    check(
        "Test 7: duplicate keys to same room", [[1, 2], [2], [], []], False
    )  # room 3 unreachable

    check("Test 8: duplicate keys, all reachable", [[1, 2], [2], [3], []], True)

    # Edge: circular keys — 1→2→1 but room 3 cut off
    check("Test 9: cycle 1↔2 but room 3 unreachable", [[1], [2], [1], []], False)

    # Edge: all rooms isolated except room 0
    check("Test 10: only room 0 reachable", [[], [2], [3], []], False)

    # Edge: keys in last room point back — still all reachable
    check("Test 11: keys zigzag 0→2→1→3", [[2], [3], [1], []], True)

    # Edge: large n, fully connected
    check(
        "Test 12: all rooms cross-connected",
        [[1, 2, 3], [0, 2, 3], [0, 1, 3], [0, 1, 2]],
        True,
    )
