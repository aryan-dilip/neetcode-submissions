class Node:
    def __init__(self, key, val):
        self.key = key
        self.val = val
        self.left = None
        self.right = None

class TreeMap:
    def __init__(self):
        self.root = None

    def insert(self, key: int, val: int) -> None:
        self.root = self._insert(self.root, key, val)
        
    def _insert(self, node, key, val):
        if not node:
            return Node(key=key, val=val)

        if key > node.key:
            node.right = self._insert(node.right, key, val)
        elif key < node.key:
            node.left = self._insert(node.left, key, val)
        else:
            node.val = val

        return node

    def get(self, key: int) -> int:
        return self._get(self.root, key)
    
    def _get(self, node, key):
        if not node:
            return -1

        if key > node.key:
            return self._get(node.right, key)
        elif key < node.key:
            return self._get(node.left, key)
        else:
            return node.val

    def getMin(self) -> int:
        min_node = self._get_min_max_node(self.root, is_min=True)
        if not min_node:
            return -1
        return min_node.val
        
    def _get_min_max_node(self, node, is_min=False) -> Optional[Node]:
        curr = node
        if not curr:
            return None

        if is_min:
            while curr and curr.left:
                curr = curr.left
        else:
            while curr and curr.right:
                curr = curr.right

        return curr

    def getMax(self) -> int:
        max_node = self._get_min_max_node(self.root)
        if not max_node:
            return -1
        return max_node.val

    def remove(self, key: int) -> None:
        self.root = self._remove(self.root, key)

    def _remove(self, node, key):
        if not node:
            return None

        # find the key first
        if key > node.key:
            node.right = self._remove(node.right, key)
        elif key < node.key:
            node.left = self._remove(node.left, key)
        else:
            # found the node -> start deletion
            if not node.left:
                return node.right
            if not node.right:
                return node.left
            
            # since both are available, find the min from the right subtree
            # replace the curr node with that min key and value
            # recursively remove the node from right subtree
            min_subtree: Optional[Node] = self._get_min_max_node(node.right, is_min=True)
            assert min_subtree
            node.key = min_subtree.key
            node.val = min_subtree.val
            node.right = self._remove(node.right, min_subtree.key)

        return node

    def getInorderKeys(self) -> List[int]:
        retval = []
        self._inorder(self.root, retval)
        return retval

    def _inorder(self, node, inorder_list):
        if not node:
            return

        self._inorder(node.left, inorder_list)
        inorder_list.append(node.key)
        self._inorder(node.right, inorder_list)




