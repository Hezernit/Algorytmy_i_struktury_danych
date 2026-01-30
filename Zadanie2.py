class BST:
    def __init__(this):
        this.root = None

    def add(this, key):
        # jeśli drzewo jest puste
        if this.root is None:
            this.root = {
                'key': key,
                'left': None,
                'right': None
            }
            return True

        node = this.root

        while True:
            # klucz już istnieje
            if key == node['key']:
                return False

            # idziemy w lewo
            elif key < node['key']:
                if node['left'] is None:
                    node['left'] = {
                        'key': key,
                        'left': None,
                        'right': None
                    }
                    return True
                node = node['left']

            # idziemy w prawo
            else:
                if node['right'] is None:
                    node['right'] = {
                        'key': key,
                        'left': None,
                        'right': None
                    }
                    return True
                node = node['right']

    def contains(this, key):
        node = this.root
        while node is not None:
            if key == node['key']:
                return True
            elif key < node['key']:
                node = node['left']
            else:
                node = node['right']
        return False


tree = BST()

print(tree.add(10))  # True
print(tree.add(5))   # True
print(tree.add(15))  # True
print(tree.add(10))  # False (duplikat)

print(tree.contains(15))  # True
print(tree.contains(99))  # False
