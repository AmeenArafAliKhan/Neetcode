from typing import List, Optional
from collections import deque

# Definition for a binary tree node.
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

class Solution:
    def levelOrderDFS(self, root: Optional[TreeNode]) -> List[List[int]]:
        # DFS: visit nodes depth-first, appending into res[depth] for each depth.
        res = []
        def dfs(node, depth):
            if not node:
                return None
            if len(res) == depth:
                res.append([])
            res[depth].append(node.val)
            dfs(node.left, depth + 1)
            dfs(node.right, depth + 1)
        dfs(root, 0)
        return res

    def levelOrderBFS(self, root: Optional[TreeNode]) -> List[List[int]]:
        # BFS: process the queue one level at a time, grouping each level's values.
        res = []
        q = deque([root])
        while q:
            qLen = len(q)
            level = []
            for _ in range(qLen):
                node = q.popleft()
                if node:
                    level.append(node.val)
                    q.append(node.left)
                    q.append(node.right)
            if level:
                res.append(level)
        return res

# Build a tree from a level-order list (None marks a missing child).
def build_tree(values: List[Optional[int]]) -> Optional[TreeNode]:
    if not values or values[0] is None:
        return None
    root = TreeNode(values[0])
    q = deque([root])
    i = 1
    while q and i < len(values):
        node = q.popleft()
        if i < len(values) and values[i] is not None:
            node.left = TreeNode(values[i])
            q.append(node.left)
        i += 1
        if i < len(values) and values[i] is not None:
            node.right = TreeNode(values[i])
            q.append(node.right)
        i += 1
    return root

if __name__ == "__main__":
    out = Solution()

    # level-order lists -> expected grouped-by-level result
    test_cases = [
        ([3, 9, 20, None, None, 15, 7], [[3], [9, 20], [15, 7]]),
        ([1], [[1]]),
        ([], []),
        ([1, 2, 3, 4, 5, 6, 7], [[1], [2, 3], [4, 5, 6, 7]]),
    ]

    for i, (values, expected) in enumerate(test_cases):
        root = build_tree(values)
        dfs = out.levelOrderDFS(root)
        bfs = out.levelOrderBFS(root)
        print(f"Test case {i + 1}: {values}")
        print(f"  DFS : {dfs}")
        print(f"  BFS : {bfs}")
        print(f"  Expected : {expected}")
        ok = dfs == bfs == expected
        print("  PASS" if ok else "  FAIL")
        print()