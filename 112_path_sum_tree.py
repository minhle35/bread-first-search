# Definition for a binary tree node.
from collections import deque
from typing import Optional, Tuple


class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


class Solution:
    def hasPathSum(
        self, root: Optional[TreeNode], targetSum: int
    ) -> Tuple[bool, list[int]]:
        if not root:
            return False, []

        queue = deque([(root, root.val, [root.val])])
        has_path = False
        paths = []
        while queue:
            node, curr_sum, path_cand = queue.popleft()
            if not node.left and not node.right and curr_sum == targetSum:
                paths.append(path_cand)
                has_path = True

            if node.left:
                queue.append(
                    (
                        node.left,
                        curr_sum + node.left.val,
                        path_cand + [node.left.val],
                    )
                )
            if node.right:
                queue.append(
                    (
                        node.right,
                        curr_sum + node.right.val,
                        path_cand + [node.right.val],
                    )
                )

        if not has_path:
            return False, []
        else:
            return (True, paths)


if __name__ == "__main__":
    root = (
        TreeNode(
            val=5,
            left=TreeNode(
                val=4,
                left=TreeNode(val=11, left=TreeNode(val=7), right=TreeNode(val=2)),
            ),
            right=TreeNode(
                val=8,
                left=TreeNode(val=13),
                right=TreeNode(val=4, right=TreeNode(val=1)),
            ),
        ),
    )
    targetSum = 22
    sol = Solution().hasPathSum(root[0], targetSum)
    print(sol)
