class Trie:
    def __init__(self):
        self.children = {}
        self.word = False

    def add_word(self, word: str) -> None:
        curr = self
        for ch in word:
            if ch not in curr.children:
                curr.children[ch] = Trie()
            curr = curr.children[ch]
        curr.word = True


class Solution:
    def findWords(self, board: list[list[str]], words: list[str]) -> list[str]:
        root = Trie()
        for word in words:
            root.add_word(word)

        ROWS, COLS = len(board), len(board[0])
        res, visit = set(), set()

        def dfs(r, c, node, word):
            if (
                r not in range(ROWS)
                or c not in range(COLS)
                or (r, c) in visit
                or board[r][c] not in node.children
            ):
                return

            visit.add((r, c))
            word += board[r][c]
            node = node.children[board[r][c]]

            if node.word:
                res.add(word)

            dfs(r + 1, c, node, word)
            dfs(r - 1, c, node, word)
            dfs(r, c + 1, node, word)
            dfs(r, c - 1, node, word)

            visit.remove((r, c))

        for r in range(ROWS):
            for c in range(COLS):
                dfs(r, c, root, "")

        return list(res)