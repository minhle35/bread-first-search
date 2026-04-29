from typing import List
from collections import defaultdict, deque
import time
from contextlib import contextmanager


@contextmanager
def time_it(label=""):
    start = time.perf_counter()
    yield
    end = time.perf_counter()
    print(f"{label} took {end - start:.4f} seconds")


class Solution:
    def findLadders(
        self, beginWord: str, endWord: str, wordList: List[str]
    ) -> List[List[str]]:
        patterns = defaultdict(list)
        for word in wordList:
            for i in range(len(word)):
                patterns[word[:i] + "*" + word[i + 1 :]].append(word)

        seen = {beginWord}
        graph = defaultdict(list)
        queue = deque([beginWord])
        found = False

        while queue and not found:
            level_visited = set()
            for _ in range(len(queue)):
                word = queue.popleft()
                for i in range(len(word)):
                    pattern = word[:i] + "*" + word[i + 1 :]
                    for neighbor in patterns[pattern]:
                        if neighbor in seen:
                            continue
                        if neighbor == endWord:
                            found = True
                        if neighbor not in level_visited:
                            queue.append(neighbor)
                            level_visited.add(neighbor)
                        graph[neighbor].append(word)
            seen |= level_visited

        res = []

        def dfs(word, path):
            if word == beginWord:
                res.append(path[::-1])
                return
            for p in graph[word]:  # graph[child] = parents → go backward
                dfs(p, path + [p])

        if found:
            dfs(endWord, [endWord])
        return res


if __name__ == "__main__":
    beginWord = "hit"
    endWord = "cog"
    wordList = ["hot", "dot", "dog", "lot", "log", "cog"]

    with time_it("backward DFS — hit -> cog"):
        print(Solution().findLadders(beginWord, endWord, wordList))

    with time_it("backward DFS — hit -> cog (alt)"):
        print(Solution().findLadders("hit", "cog", ["hot", "hog", "cot", "log", "cog"]))
