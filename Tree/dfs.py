class Node:
    def __init__(self, data, left=None, right=None):
        self.left = left
        self.data = data
        self.right = right


root = Node(1)
root.left=Node(2)
root.left.left=Node(4)
root.left.right=Node(5)
root.right=Node(3)
root.right.left=Node(6)
root.right.right=Node(7)


def preorder(node):
    if node is None:
        return 
    print(node.data, end=" ")
    preorder(node.left)
    preorder(node.right)
preorder(root)

print()
def inorder(node):
    if node is None:
        return
    inorder(node.left)
    print(node.data, end=" ")
    inorder(node.right)
inorder(root)



print()
def postorder(node):
    if node is None:
        return
    postorder(node.left)
    postorder(node.right)
    print(node.data, end=" ")
postorder(root)
