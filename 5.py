class Node:
    def __init__(self, data):   # Correct constructor
        self.data = data
        self.next = None
        

def trav(head):
    cur = head
    while cur:
        print(cur.data, end=" -> ")
        cur = cur.next
    print("null")

def delete(head, ntd):
    if head == ntd:
        return head.next
    
    cur = head
    while cur.next and cur.next != ntd:
        cur = cur.next
    
    if cur.next is None:
        return head
    
    cur.next = cur.next.next
    return head

def insert(head,nn,pos):
    if pos == 1:
        nn.next=head
        return nn
    cur =head
    for _ in range(pos-2):
        if cur.next is None:
            break
        cur=cur.next
        nn.next=cur.next
        cur.next=nn
        return head
            

# Create nodes
node1 = Node(7)
node2 = Node(11)
node3 = Node(3)
node4 = Node(2)

# Link nodes
node1.next = node2
node2.next = node3
node3.next = node4

# Traverse before deletion
trav(node1)

# Delete node3
node1 = delete(node1, node3)

# Traverse after deletion
trav(node1)
nn=Node(99)
node1=insert(node1,nn,3)
trav(node1) 


class Node:
    def _init__(self,data):
        self.data=data
        self.next=None
    def trav(head):
        cur=head
        while cur:
            print(cur.data,end=" ->")
            cur=cur.next
            print("null")
    def delete(head,ntd):
        if head==ntd:
            return head.next
        
        cur=head
        while cur.next and cur.next != ntd:
            cur=cur.next
        if cur.next is None:
            return head
        cur.next =cur.next.next 
        return head
    node1=Node(7)
    node2=Node(11)                
    node3=Node(3)
    
    node4=Node(2)
    
    node1.next=node2
    node2.next=node3
    node3.next=node4
    trav(node1)
    node1=delete(node1,node3)
    trav(node1)                
                
                

def is_palindrome(s):
    # Base case: if string length is 0 or 1, it's a palindrome
    if len(s) <= 1:
        return True
    
    # Check first and last characters
    if s[0] != s[-1]:
        return False
    
    # Recursive call on the substring without first and last characters
    return is_palindrome(s[1:-1])


# Example usage
word = input("Enter a word: ")
if is_palindrome(word):
    print("Palindrome")
else:
    print("Not a palindrome")


def is_palindrome(s):
    if len(s)<=1:
        return True
    if s[0]!=s[-1]:
        return False
    return is_palindrome(s[1:-1]) 

word = input("Enter a word: ")
if is_palindrome(word):
    print("Palindrome")
else:
    print("Not a palindrome")


def sum(n):
    if not n:
        return 0
    else:
        return n[0]+sum(n[1:])
    
print(sum([1,7,3]))    

def add_list(a,b,i=0):
    if i==len(a):
       return []
    return [a[i]+b[i]]+add_list(a,b,i+1)
list1=[1,2,3]
list2=[4,7,8]

result=add_list(list1,list2)
print("sum of two list:",result) 


def factorial(n):
    if n==0 or n==1:
        return 1
    else:
       return n*factorial(n-1)
       
num=int(input("enter the number:"))
print("Factorial=",factorial(num)) 

def factorial_loop(n):
    result = 1
    for i in range(1, n + 1):
        result *= i
    return result

num = int(input("Enter a number: "))
print("Factorial:", factorial_loop(num))

n=10
a=0
b=1

for i in range(10):
    if i==0 or i==1:
        print(i,end=" ")
    else:
        c=a+b
        print(c,end=" ")
        a=b
        b=c
        
    
    
      