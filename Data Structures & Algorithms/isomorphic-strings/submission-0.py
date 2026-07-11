class Solution:
    def isIsomorphic(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False

        return self.can_convert_to(s, t) and self.can_convert_to(t, s)

    def can_convert_to(self, s: str, t: str) -> bool:
        mappings = {}
        for i in range(len(s)):
            if s[i] in mappings and mappings[s[i]] != t[i]:
                return False
            mappings[s[i]] = t[i]
        
        return True

    
