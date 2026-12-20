from typing import List, Optional
from collections import deque

# Definition for a binary tree node.
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

class Solution:
    def buildTree(self, preorder: List[int], inorder: List[int]) -> Optional[TreeNode]:
        # preorder[0] is always the root. Find it in inorder: everything to its
        # left is the left subtree, everything to its right is the right subtree.
        # A dict gives O(1) lookup of each value's position in inorder.
        # dfs(l, r) rebuilds the subtree spanning inorder[l..r], consuming
        # preorder left-to-right via self.pre_idx.
        indices = {val: idx for idx, val in enumerate(inorder)}
        self.pre_idx = 0

        def dfs(l, r):
            if l > r:
                return None
            root_val = preorder[self.pre_idx]
            self.pre_idx += 1
            root = TreeNode(root_val)
            mid = indices[root_val]
            root.left = dfs(l, mid - 1)
            root.right = dfs(mid + 1, r)
            return root

        return dfs(0, len(inorder) - 1)

# Serialize a tree to a level-order list (trailing Nones trimmed) for comparison.
def tree_to_list(root: Optional[TreeNode]) -> List[Optional[int]]:
    if not root:
        return []
    res = []
    q = deque([root])
    while q:
        node = q.popleft()
        if node:
            res.append(node.val)
            q.append(node.left)
            q.append(node.right)
        else:
            res.append(None)
    while res and res[-1] is None:
        res.pop()
    return res

if __name__ == "__main__":
    out = Solution()

    # (preorder, inorder) -> expected tree as level-order list
    test_cases = [
        (([3, 9, 20, 15, 7], [9, 3, 15, 20, 7]), [3, 9, 20, None, None, 15, 7]),
        (([-1], [-1]), [-1]),
        (([], []), []),
        (([1, 2], [2, 1]), [1, 2]),          # left-skewed
        (([1, 2], [1, 2]), [1, None, 2]),    # right-skewed
    ]

    for i, ((preorder, inorder), expected) in enumerate(test_cases):
        root = out.buildTree(preorder, inorder)
        res = tree_to_list(root)
        print(f"Test case {i + 1}: preorder={preorder}, inorder={inorder}")
        print("This is the result: ", res)
        print("Expected          : ", expected)
        print("  PASS" if res == expected else "  FAIL")
        print()