#python program for tree traversals
#A class that represents an individuals node in a binary tree
class Node:
    def __init__(self,key):
        self.left=None
        self.right=None
        self.key=key

#A function to do inorder tree traversals 
def printInorder(root):
    if root:
        #first recur on left child
        printInorder(root.left)
        #then print the data of node
        print(root.key)
        #now recur on right child
        printInorder(root.right)

#A function to do postorder tree traversals 
def printPostorder(root):
    if root:
        #first recur on left child
        printPostorder(root.left)
        #then recur on right child
        printPostorder(root.right)
        #now print data of node
        print(root.key)

#A function to do pretorder tree traversals 
def printPreorder(root):
    if root:
        
        #first print data of node
        print(root.key)
        #then recur on left child
        printPreorder(root.left)
        #then recur on right child
        printPreorder(root.right)

#driver code
root=Node(1)
root.left=Node(2)
root.right=Node(3)
root.left.left=Node(4)
root.left.right=Node(5)

print("Inorder Traversals of binary tree is")
printInorder(root)

print("/n Postorder Traversals of binary tree is")
printPostorder(root)
print("/n Preorder Traversals of binary tree is")
printPreorder(root)