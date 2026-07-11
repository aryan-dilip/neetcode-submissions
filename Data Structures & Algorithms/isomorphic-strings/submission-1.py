class Solution:
    def isIsomorphic(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False

        mapping_st, mapping_ts = {}, {}

        for i in range(len(s)):
            if s[i] in mapping_st and mapping_st[s[i]] != t[i]:
                return False
            if t[i] in mapping_ts and mapping_ts[t[i]] != s[i]:
                return False
            
            mapping_st[s[i]] = t[i]
            mapping_ts[t[i]] = s[i]

        return True