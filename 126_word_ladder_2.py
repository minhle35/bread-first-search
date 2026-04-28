from typing import List
from collections import defaultdict, deque


class Solution:
    def findLadders(
        self,
        beginWord: str,
        endWord: str,
        wordList: List[str],
    ) -> List[List[str]]:
        if endWord not in wordList:
            return []
        # pre-compute neighbor map to elimiate 26xL inner loop
        pattern_map = defaultdict(list)
        for word in wordList:
            for i in range(len(word)):
                pattern_map[word[:i] + "*" + word[i + 1 :]].append(word)
        # build a graph of valid shortest path (edges)
        graph = defaultdict(list)
        queue = deque([beginWord])
        found = False
        visited = {beginWord}

        while queue and not found:
            level_visited = set()
            for _ in range(len(queue)):
                word = queue.popleft()
                print(f"word from queue: {word}")
                for i in range(len(word)):
                    for neighbor in pattern_map[word[:i] + "*" + word[i + 1 :]]:
                        print(
                            f".   i: {i} - neightbor: {neighbor} - pattern: {word[:i] + '*' + word[i + 1 :]} - list: {pattern_map[word[:i] + '*' + word[i + 1 :]]} \n"
                        )
                        if neighbor == endWord:
                            found = True
                        if neighbor not in visited:
                            graph[word].append(neighbor)
                            level_visited.add(neighbor)
                            queue.append(neighbor)
                            print(f".   level visited: {level_visited}")
                            print(f".   Queue: {queue}")
                            print(".   Graph:\n")
                            for k, v in graph.items():
                                print(f".   key: {k} - v: {v}")

            for word in level_visited:
                visited.add(word)
            print(f"Visited after one level: {visited}")
        if not found:
            return []

        print("Found endword, queue: \n")
        print(queue)
        print("Graph")
        for k, v in graph.items():
            print(f".   key: {k} - v: {v}")

        result = []

        return result


if __name__ == "__main__":
    beginWord = "hit"
    endWord = "cog"
    # wordList = ["hot", "dot", "dog", "lot", "log", "cog"]
    wordList = ["hot", "hog", "cot", "log", "cog"]

    sol = Solution().findLadders(beginWord, endWord, wordList)
    print(sol)
