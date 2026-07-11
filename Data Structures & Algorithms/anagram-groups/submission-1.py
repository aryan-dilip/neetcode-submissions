class Solution:
    # Uses HashSet and store the tuple[0...26] as key and values as list
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        groups = defaultdict(list)

        for word in strs:
            tup = [0] * 26
            for ch in word:
                idx = ord(ch) - ord("a")
                tup[idx] += 1

            groups[tuple(tup)].append(word)

        return list(groups.values())
