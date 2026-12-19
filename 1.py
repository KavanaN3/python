print("Hello,World!")

a=10
b=2
print(a+b)
print(a-b)
print(a*b)
print(a/b)
print(a//b)
print(a**b)

a=int(input("enter the first number:"))
b=int(input("enter the second number:"))
print("before swap:")
print("a=",a)
print("b=",b)
temp=a
a=b
b=temp
print("after swap:")
print("a=",a)
print("b=",b)

a=int(input("enter the first number:"))
b=int(input("enter the second number:"))
print("before swap:")
print("a=",a)
print("b=",b)
a,b=b,a
print("after swap:")
print("a=",a)
print("b=",b)

