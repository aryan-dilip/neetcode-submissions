class TrieNode:
    def __init__(self):
        self.children = {} # maps ch -> TrieNode
        self.word = False


class WordDictionary:
    def __init__(self):
        self.root = TrieNode()

    def addWord(self, word: str) -> None:
        curr = self.root
        for ch in word:
            if ch not in curr.children:
                curr.children[ch] = TrieNode()
            curr = curr.children[ch]
        
        curr.word = True

    def search(self, word: str) -> bool:
        def dfs(i: int, trie_node: TrieNode) -> bool:
            curr = trie_node

            for j in range(i, len(word)):
                ch = word[j]

                if ch == ".":
                    # recursively look at each children
                    for child_node in curr.children.values():
                        if dfs(j + 1, child_node):
                            return True
                    # no word exist
                    return False
                else:
                    if ch not in curr.children:
                        return False
                    curr = curr.children[ch]

            return curr.word

        return dfs(0, self.root)
        
