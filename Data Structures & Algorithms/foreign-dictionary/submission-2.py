class Solution:
    def foreignDictionary(self, words: List[str]) -> str:
        outgoing = {c:set() for word in words for c in word}
        incoming = {c:0 for c in outgoing.keys()}

        for i in range(1, len(words)):
            w1, w2 = words[i - 1], words[i]
            max_len = min(len(w1), len(w2))
            if len(w1) > len(w2) and w1[:max_len] == w2[:max_len]:
                return ""

            for j in range(max_len):
                if w1[j] != w2[j]:
                    if w2[j] not in outgoing[w1[j]]:
                        outgoing[w1[j]].add(w2[j])
                        incoming[w2[j]] += 1
                    break

        queue = collections.deque([c for c, i in incoming.items() if i == 0])
        res = ""
        while queue:
            c = queue.popleft()
            res += c
            for nei in outgoing[c]:
                incoming[nei] -= 1
                if incoming[nei] == 0:
                    queue.append(nei)
        print(f'res:{res}, outgoing:{outgoing}')
        return res if len(res) == len(outgoing) else ""


    ## DFS
    # def foreignDictionary(self, words: List[str]) -> str:
    #     outgoing = {c:set() for word in words for c in word}
    #     incoming = {c:0 for c in outgoing.keys()}

    #     for i in range(1, len(words)):
    #         w1, w2 = words[i - 1], words[i]
    #         minLen = min(len(w1), len(w2))
    #         if len(w1) > len(w2) and w1[:minLen] == w2[:minLen]:
    #             return ""

    #         for j in range(minLen):
    #             if w1[j] != w2[j]:
    #                 outgoing[w1[j]].add(w2[j])
    #                 incoming[w2[j]] += 1
    #                 break

    #     visited = set()
    #     visiting = set()
    #     res = []

    #     def dfs(c):
    #         if c in visiting:
    #             return False
    #         elif c in visited:
    #             return True
            
    #         visiting.add(c)

    #         for neighbor in outgoing[c]:
    #             if not dfs(neighbor):
    #                 return False
            
    #         visited.add(c)
    #         visiting.remove(c)
    #         res.append(c)
    #         return True

    #     for c in outgoing:
    #         if not dfs(c):
    #             return ""

    #     res.reverse()
    #     return "".join(res)
            

