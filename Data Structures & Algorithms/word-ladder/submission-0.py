class Solution:
    def ladderLength(self, beginWord: str, endWord: str, wordList: List[str]) -> int:
        if endWord not in wordList:
            return 0

        neighbors = collections.defaultdict(list)
        wordList.append(beginWord)
        # Store a pattern in the adjacency list
        for word in wordList:
            for j in range(len(word)):
                pattern = word[:j] + '*' + word[j + 1:]
                neighbors[pattern].append(word)

        queue = deque([beginWord])
        visit = set([beginWord])
        length = 1

        while queue:
            for i in range(len(queue)):
                word = queue.popleft()
                
                if word == endWord:
                    return length

                # Get the unvisited neibors from the pattern
                for j in range(len(word)):
                    pattern = word[:j] + '*' + word[j + 1:]
                    for neighbor in neighbors[pattern]:
                        if neighbor not in visit:
                            visit.add(neighbor)
                            queue.append(neighbor)
            length += 1

        # Couldn't connect the graph
        return 0
        