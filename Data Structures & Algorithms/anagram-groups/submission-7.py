class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        retval = collections.defaultdict(list)

        for elem in strs:
            count_elem = str(sorted(elem))

            retval[count_elem].append(elem)

        return [elems for elems in retval.values()]