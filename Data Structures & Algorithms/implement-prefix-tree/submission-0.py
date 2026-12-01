class TrieNode:
    def __init__(self):
        self.children = [None] * 26
        self.isWord = False

class PrefixTree:
    def __init__(self):
        self.root = TrieNode()

    def insert(self, word: str) -> None:
        cur = self.root
        for letter in word:
            i = ord(letter) - ord('a')
            if not cur.children[i]:
                cur.children[i] = TrieNode()
            cur = cur.children[i]
        cur.isWord = True

    def search(self, word: str) -> bool:
        cur = self.root
        for letter in word:
            i = ord(letter) - ord('a')
            if not cur.children[i]:
                return False
            cur = cur.children[i]
        return cur.isWord

    def startsWith(self, prefix: str) -> bool:
        cur = self.root
        for letter in prefix:
            i = ord(letter) - ord('a')
            if not cur.children[i]:
                return False
            cur = cur.children[i]
        return True
        
        