class TrieNode:
    def __init__(self, val = ""):
        self.val = val
        self.children = {} # letter to the TrieNode map


class Solution:
    def findDifferentBinaryString(self, nums: List[str]) -> str:
        trie = TrieNode()

        for num in nums:
            trieHead = trie
            for char in num:
                if char not in trieHead.children:
                    trieHead.children[char] = TrieNode(char)

                trieHead = trieHead.children[char]
                # add char to children in trie nodeVal
                # move to that child

        # once we construct trie, we go dfs through it and check the first child that doesn't exist
        depth = len(nums)
        def dfs(layer, node):
            if (layer == depth):
                return (node.val, True)
            if "1" not in node.children:
                return (node.val + (depth - layer) * "1", False)
            if "0" not in node.children:
                return (node.val + (depth - layer) * "0", False)

            leftStr, inTrie = dfs(layer + 1, node.children["0"])
            if not inTrie:
                return (node.val + leftStr, inTrie)

            rightStr, inTrie = dfs(layer + 1, node.children["1"])
            return (node.val + rightStr, inTrie)

        res, inTrie = dfs(0, trie)
        return res

            




        # n distinct strings, n chars long
        # trie structure 



            # empty 

        # 0         # 1

    # 0     1      0    1

#   0  1   0 1.  0 1.   0. 1



