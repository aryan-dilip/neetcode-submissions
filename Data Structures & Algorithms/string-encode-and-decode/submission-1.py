class Solution:
    def encode(self, strs: List[str]) -> str:
        # Encode it like this
        # <number of letters>#<letter>

        res = ""
        for s in strs:
            chars = len(s)
            res += f"{chars}#{s}"

        return res

    def decode(self, s: str) -> List[str]:
        
        def extract(i):
            chars = ""
            while s[i] != '#':
                chars += s[i]
                i += 1

            i += 1
            num_chars = int(chars)
            res = s[i:i + num_chars]   

            return (i + num_chars, res)

        i = 0
        res = []
        while i < len(s):
            i, extracted = extract(i)
            res.append(extracted)

        return res



