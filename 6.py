# Implementation stack in ds of python
class Stack:
    def __init__(self):
        self.s=[0]*5
        self.top=-1
    def push(self,data):
        if(self.top==4):
            print("Stack overflow")
        else:
            self.top+=1
            self.s[self.top]=data
            print(self.s[self.top],"->Pushed")  
    def pop(self):
        if(self.top==-1):
            print("Stack underflow")
        else:
           self.s[self.top]=0
           self.top-=1
    def peek(self):
        if(self.top==-1):
            print("Stack underflow")
        else:
            print(self.s[self.top],"->Peek Element")           
             
ob=Stack()
ob.push(90)
ob.push(910)
ob.push(45)
ob.push(80)
ob.push(55)
ob.pop()
ob.peek()
print(ob.s)        

# Implementation Queue in ds of python

class Queue:
    def __init__(self):
        self.q=[0]*5
        self.front=-1
        self.rear=-1
    def enque(self,data):
        if self.rear==4:
            print("queue is full")
        else:
            self.front=0
            self.rear+=1
            self.q[self.rear]=data
            print(self.q[self.rear],"->inserted into queue")
    def deque(self):
             if self.rear==-1:
                 print("queue is empty")
             else:
                 self.q[self.front]=0
                 self.front+=1
    def peek(self):
        if(self.rear==-1):
            print("queue is empty")
        else:
            print("Peek element :",self.q[self.front])                 
ob=Queue()
ob.enque(56)
ob.enque(67)
ob.enque(100)
ob.enque(100)
ob.enque(100)
ob.deque()
ob.peek()
print(ob.q)

# Implementation tree in ds of python
class Tree:
     def __init__(self,data):
         self.data=data
         self.left=None
         self.right=None
def count(root):
    if root is None:
        return 0
    return 1+count(root.left)+count(root.right) 
def sum(root):
    if root is None:
        return 0;
    return root.data+sum(root.left)+sum(root.right) 
root=Tree(1)
root.left=Tree(2)
root.right=Tree(3)
root.left.left=Tree(4)
root.left.right=Tree(5)
root.right.left=Tree(6)
root.right.right=Tree(7)
print("count of nodes:",count(root))  
print("sum of nodes:",sum(root))

class Treenode:
    def __init__(self, data):
        self.data = data
        self.left = None
        self.right = None

    # Inorder (left -> root -> right)
    @staticmethod
    def Inorder(root):
        if root is not None:
            Treenode.Inorder(root.left)
            print(root.data, end=" ")
            Treenode.Inorder(root.right)

    # Preorder (root -> left -> right)
    @staticmethod
    def Preorder(root):
        if root is not None:
            print(root.data, end=" ")
            Treenode.Preorder(root.left)
            Treenode.Preorder(root.right)

    # Postorder (left -> right -> root)
    @staticmethod
    def Postorder(root):
        if root is not None:
            Treenode.Postorder(root.left)
            Treenode.Postorder(root.right)
            print(root.data, end=" ")


# Build tree
root = Treenode(67)
root.left = Treenode(78)
root.right = Treenode(34)
root.left.left = Treenode(89)
root.right.left = Treenode(87)
root.left.right = Treenode(58)
root.right.right = Treenode(56)


# Traversals
Treenode.Inorder(root)
print()
Treenode.Preorder(root)
print()
Treenode.Postorder(root)
print()
