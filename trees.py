#binary search tree
'''non linear datastructure/hieraraical data structure
tree
nodes
edge
leaf
sibling
types of trees
    proper tree-2 children 
    binary tree
    avl tree
    reb-black tree
    n-ary tree-n no of childern
    
             R
           /  \'''
          r    l
inorder:l->R->r
preorder:R->l->r
postorder:l->r->R   '''
#code to demonstrate a binary search tree cinversion in to a inorder traversed path
'''class node():
    def __init__(self,data):
        self.data=data
        self.left=None
        self.right=None
def insert(root,value):
    if root is None:
        return node(value)
    if value<root.data:
        root.left=insert(root.left,value)
    if value>root.data:
        root.right=insert(root.right,value)
    return root
def inorder(root):
    if root:
        inorder(root.left)
        print(root.data,end=" ")
        inorder(root.right)
values=list(map(int,input("enter elements:").split()))
root=None
for v in values:
    root=insert(root,v)
print(inorder(root))'''

#code to demonstrate a binary search tree inversion in to a preorder traversed path
'''class node():
    def __init__(self,data):
        self.data=data
        self.left=None
        self.right=None
def insert(root,value):
    if root is None:
        return node(value)
    if value<root.data:
        root.left=insert(root.left,value)
    if value>root.data:
        root.right=insert(root.right,value)
    return root
def preorder(root):
    if root:
        print(root.data,end=" ")
        preorder(root.left)
        preorder(root.right)
values=list(map(int,input("enter elements:").split()))
root=None
for v in values:
    root=insert(root,v)
print(preorder(root))'''

#code to demonstrate a binary search tree inversion in to a postorder traversed path
'''class node():
    def __init__(self,data):
        self.data=data
        self.left=None
        self.right=None
def insert(root,value):
    if root is None:
        return node(value)
    if value<root.data:
        root.left=insert(root.left,value)
    if value>root.data:
        root.right=insert(root.right,value)
    return root
def postorder(root):
    if root:
        print(root.data,end=" ")
        postorder(root.left)
        postorder(root.right)
values=list(map(int,input("enter elements:").split()))
root=None
for v in values:
    root=insert(root,v)
print(postorder(root))'''

#code to delete an element in the tree
#code todemonstrate a binary search treeconversion and delete the leaf
class node:
    def __init__(self,data):
        self.data=data
        self.left=None
        self.right=None
def insert(root,val):
    if root is None:
        return node(val)
    if val<root.data:
        root.left=insert(root.left,val)
    else:#if val >root.data:
        root.right=insert(root.right,val)
    return root
def delete(root,val):
    if root is None:
        return None
    if val<root.data:
        root.left=delete(root.left,val)
    elif val>root.data:
        root.right=delete(root.right,val)
    else:
        if root.left is None:
            return root.right
        if root.right is None:
            return root.left
        temp=root.right
        while temp.left:
            temp=temp.left
        root.data=temp.data
        root.right=delete(root.right,temp.data)
    return root
def inorder(root):
    if root:
        inorder(root.left)
        print(root.data,end=" ")
        inorder(root.right)
    return root
values=list(map(int,input("enter elements :").split()))
root=None
for v in values:
    root=insert(root,v)
print("before deleted:")
inorder(root)
key=int(input("enter value to delete:"))
root=delete(root,key)
print("after deleting:")
inorder(root)