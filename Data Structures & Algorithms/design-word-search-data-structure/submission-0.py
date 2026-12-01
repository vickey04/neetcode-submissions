class TrieNode:
    def __init__(self):
        self.children = {}
        self.isWord = False

class WordDictionary:

    def __init__(self):
        self.rootNode = TrieNode()

    def addWord(self, word: str) -> None:
        curr = self.rootNode
        for letter in word:
            if letter not in curr.children:
                curr.children[letter] = TrieNode()
            curr = curr.children[letter]
        curr.isWord = True

    def search(self, word: str) -> bool:

        def dfs(i, node):
            curr = node
            for j in range(i, len(word)):
                letter = word[j]
                if letter == ".":
                    for child in curr.children.values():
                        if dfs(j + 1, child):
                            return True
                    return False
                else:
                    if letter not in curr.children:
                        return False
                    curr = curr.children[letter]
            return curr.isWord

        return dfs(0, self.rootNode)