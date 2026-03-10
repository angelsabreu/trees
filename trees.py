class Node:
    def __init__(self,value):
        self.values = value
        self.left = None
        self.right = None

root = Node("A")
root.left = Node("B")
root.right = Node("C")

root.left.left = Node("D")
root.right.right = Node("E")

print("Tree created")