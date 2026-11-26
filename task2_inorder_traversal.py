from tree_utils import TreeNode, build_tree


# Ітеративно відвідує ліве піддерево, вузол і праве піддерево.
def inorderTraversal(root) -> list:
    values = []
    stack = []
    node = root
    while stack or node is not None:
        while node is not None:
            stack.append(node)
            node = node.left

        node = stack.pop()
        values.append(node.val)
        node = node.right
    return values


if __name__ == "__main__":
    assert inorderTraversal(build_tree([1, None, 2, 3])) == [1, 3, 2]
    assert inorderTraversal(build_tree([])) == []
    assert inorderTraversal(build_tree([1])) == [1]
    assert inorderTraversal(build_tree([0, -2, 0, None, -1])) == [-2, -1, 0, 0]
    assert inorderTraversal(build_tree([3, None, 2, None, 1])) == [3, 2, 1]

    root = None
    for value in range(10_000):
        root = TreeNode(value, left=root)
    assert inorderTraversal(root) == list(range(10_000))
    print("OK")
