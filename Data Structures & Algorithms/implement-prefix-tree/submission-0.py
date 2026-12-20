class TrieNode:
    def __init__(self):
        self.children = {}
        self.endOfWord = False

class PrefixTree:

    def __init__(self):
        self.root = TrieNode() # creates a starting empty tree

    def insert(self, word: str) -> None:
        cur = self.root
        
        for c in word: 
            if c not in cur.children: # if char is not in tree yet
                cur.children[c] = TrieNode()
            cur = cur.children[c] # char already in tree 
        cur.endOfWord = True
        
    def search(self, word: str) -> bool:
        cur = self.root

        for c in word: 
            if c not in cur.children:
                return False
            else:
                cur = cur.children[c]
        
        return cur.endOfWord

    def startsWith(self, prefix: str) -> bool:
        cur = self.root

        for c in prefix: 
            if c not in cur.children:
                return False
            else:
                cur = cur.children[c]
        
        return True