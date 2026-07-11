class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        anagrams = collections.defaultdict(list)

        for elem in strs:
            key = "".join(sorted(elem))
            anagrams[key].append(elem)

        res = []
        for grams in anagrams.values():
            res.append(grams)

        return res