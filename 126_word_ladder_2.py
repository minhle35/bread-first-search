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
        print("\n")
        for k, v in pattern_map.items():
            print("*" * 2, "key:", k)
            print("*" * 2, "value:", v)
        print("\n")

        result = []
        shortest = float("inf")
        queue = deque([([beginWord], {beginWord})])

        while queue:
            path, path_set = queue.popleft()
            current_word = path[-1]

            if len(path) > shortest:
                continue

            if current_word == endWord:
                shortest = len(path)
                result.append(path)
                continue

            for i in range(len(current_word)):
                pattern = current_word[:i] + "*" + current_word[i + 1 :]
                for next_word in pattern_map[pattern]:
                    if len(path) + 1 <= shortest:
                        queue.append((path + [next_word], path_set | {next_word}))

        return result


if __name__ == "__main__":
    beginWord = "hit"
    endWord = "cog"
    # wordList = ["hot", "dot", "dog", "lot", "log", "cog"]
    wordList = ["hot", "hog", "cot", "log", "cog"]

    sol = Solution().findLadders(beginWord, endWord, wordList)
    print(sol)
