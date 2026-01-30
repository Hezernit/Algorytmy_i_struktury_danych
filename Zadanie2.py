class BSTNode:
    def __init__(self, key):
        self.key = key
        self.left = None
        self.right = None


def bst_insert(root, key):
    if root is None:
        return BSTNode(key)

    if key < root.key:
        root.left = bst_insert(root.left, key)
    elif key > root.key:
        root.right = bst_insert(root.right, key)

    return root


# użycie
root = None
root = bst_insert(root, 10)
root = bst_insert(root, 5)
root = bst_insert(root, 15)
root = bst_insert(root, 3)
root = bst_insert(root, 7)

