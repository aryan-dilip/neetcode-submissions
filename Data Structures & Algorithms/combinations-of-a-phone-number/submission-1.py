class Solution:
    def letterCombinations(self, digits: str) -> List[str]:
        number_to_char = {
            "2": ['a', 'b', 'c'],
            "3": ['d', 'e', 'f'],
            "4": ['g', 'h', 'i'],
            "5": ['j', 'k', 'l'],
            "6": ['m', 'n', 'o'],
            "7": ['p', 'q', 'r', 's'],
            "8": ['t', 'u', 'v'],
            "9": ['w', 'x', 'y', 'z']
        }

        subsets = []

        if not digits:
            return subsets

        def backtrack(i: int, curr: str):
            if i >= len(digits):
                subsets.append(curr)
                return
            
            # iterate through the combinations
            for ch in number_to_char[digits[i]]:
                backtrack(i + 1, f"{curr}{ch}")

        backtrack(0, "")
        return subsets