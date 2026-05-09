class BPlusNode:

    def __init__(self, leaf=False):

        self.leaf = leaf
        self.keys = []
        self.children = []
        self.next = None
        
class BPlusTree:

    def __init__(self, t=3):

        self.root = BPlusNode(True)
        self.t = t

    # SEARCH
    def search(self, key, node=None):

        if node is None:
            node = self.root

        i = 0

        while i < len(node.keys) and key > node.keys[i]:
            i += 1

        if node.leaf:

            if i < len(node.keys) and node.keys[i] == key:
                return node.children[i]

            return None

        return self.search(key, node.children[i])

    # INSERT
    def insert(self, key, value):

        root = self.root

        if len(root.keys) == (2 * self.t - 1):

            new_root = BPlusNode(False)
            new_root.children.append(root)

            self.split_child(new_root, 0)

            self.root = new_root

        self.insert_non_full(self.root, key, value)

    def insert_non_full(self, node, key, value):

        if node.leaf:

            i = 0

            while i < len(node.keys) and node.keys[i] < key:
                i += 1

            node.keys.insert(i, key)
            node.children.insert(i, value)

        else:

            i = 0

            while i < len(node.keys) and key >= node.keys[i]:
                i += 1

            child = node.children[i]

            if len(child.keys) == (2 * self.t - 1):

                self.split_child(node, i)

                if key >= node.keys[i]:
                    i += 1

            self.insert_non_full(node.children[i], key, value)

    # SPLIT
    def split_child(self, parent, index):

        t = self.t

        node = parent.children[index]

        new_node = BPlusNode(node.leaf)

        mid = t - 1

        if node.leaf:

            new_node.keys = node.keys[mid:]
            new_node.children = node.children[mid:]

            node.keys = node.keys[:mid]
            node.children = node.children[:mid]

            new_node.next = node.next
            node.next = new_node

            parent.keys.insert(index, new_node.keys[0])

        else:

            parent.keys.insert(index, node.keys[mid])

            new_node.keys = node.keys[mid + 1:]
            node.keys = node.keys[:mid]

            new_node.children = node.children[mid + 1:]
            node.children = node.children[:mid + 1]

        parent.children.insert(index + 1, new_node)

    # DELETE
    def delete(self, key):

        node = self.root

        while not node.leaf:

            i = 0

            while i < len(node.keys) and key >= node.keys[i]:
                i += 1

            node = node.children[i]

        if key in node.keys:

            idx = node.keys.index(key)

            node.keys.pop(idx)
            node.children.pop(idx)

            return True

        return False