class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        anagrams = collections.defaultdict(list)

        def count_tuple(word) -> tuple[int]:
            counts = [0] * 26
            for ch in word:
                counts[ord(ch) - ord('a')] += 1
            return tuple(counts)

        for elem in strs:
            key = count_tuple(elem)
            anagrams[key].append(elem)

        return list(anagrams.values())