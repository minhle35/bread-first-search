from typing import List
from collections import deque


class Solution:
    def findLadders(
        self,
        beginWord: str,
        endWord: str,
        wordList: List[str],
    ) -> List[List[str]]:
        if endWord not in wordList:
            return []
        word_set = set(wordList)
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
                for c in "abcdefghijklmnopqrstuvwxyz":
                    next_word = current_word[:i] + c + current_word[i + 1 :]

                    if next_word in word_set and next_word not in path_set:
                        queue.append((path + [next_word], path_set | {next_word}))

        return result


if __name__ == "__main__":
    beginWord = "hit"
    endWord = "cog"
    # wordList = ["hot", "dot", "dog", "lot", "log", "cog"]
    wordList = ["hot", "hog", "cot", "log", "cog"]

    sol = Solution().findLadders(beginWord, endWord, wordList)
    print(sol)
