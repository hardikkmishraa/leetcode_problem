from collections import defaultdict
from typing import List

class Solution:
    def findLadders(self, beginWord: str, endWord: str, wordList: List[str]) -> List[List[str]]:

        wordSet = set(wordList)

        if endWord not in wordSet:
            return []

        parents = defaultdict(set)

        level = {beginWord}
        visited = {beginWord}

        found = False

        # BFS
        while level and not found:

            next_level = set()

            for word in level:

                for i in range(len(word)):

                    for ch in "abcdefghijklmnopqrstuvwxyz":

                        if ch == word[i]:
                            continue

                        new_word = word[:i] + ch + word[i+1:]

                        if new_word in wordSet and new_word not in visited:

                            parents[new_word].add(word)
                            next_level.add(new_word)

                            if new_word == endWord:
                                found = True

            visited.update(next_level)
            level = next_level

        if not found:
            return []

        # Backtracking
        result = []
        path = [endWord]

        def dfs(word):

            if word == beginWord:
                result.append(path[::-1])
                return

            for parent in parents[word]:

                path.append(parent)
                dfs(parent)
                path.pop()

        dfs(endWord)

        return result