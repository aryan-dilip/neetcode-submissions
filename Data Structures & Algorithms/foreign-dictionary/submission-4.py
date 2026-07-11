class Solution:
    def foreignDictionary(self, words: List[str]) -> str:
        outgoing = {c: set() for word in words for c in word}
        incoming = {c: 0 for word in words for c in word}

        for i in range(1, len(words)):
            w1, w2 = words[i - 1], words[i]
            min_len = min(len(w1), len(w2))
            if len(w1) > len(w2) and w1[:min_len] == w2[:min_len]:
                # not allowed
                return ""

            for j in range(min_len):
                if w1[j] != w2[j]:
                    if w2[j] not in outgoing[w1[j]]:
                        outgoing[w1[j]].add(w2[j])
                        incoming[w2[j]] += 1
                    break

        queue = deque([c for c, i in incoming.items() if i == 0])

        res = ""
        while queue:
            c = queue.popleft()
            res += c
            for next in outgoing[c]:
                incoming[next] -= 1
                if incoming[next] == 0:
                    queue.append(next)

        return res if len(res) == len(outgoing) else ""
