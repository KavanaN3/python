ab=5
cd=3
print(ab|cd)
print(ab&cd)
print(ab^cd)
print(ab<<2)
print(ab>>1)
name="programming"
print("yt" in name)
print("python" not in name)
b=int(input("enter your age:"))
if b >= 18:
    print("you are an adult")
if b < 18:
    print("you are a minor")
a=11
b=12
print(a>=10 and b>=10)

a=11
b=4
print(a>=10 or b<=5)

a=11
b=4
print(not(a<=b))



x=5
x*=4
print(x)
print("hello,\\world!")

text="PythonPrgramming"
print(text[7:])

a=input("Enter your name: !")
b=input("enter your age:")

print("Hello ," + a + "you are"+ b + "years old.")
print(f"Hello,{a}! you are {b} years old.")

print(a.upper())
print(a.lower())
print(a.replace(" ","_"))
print(a.strip())
print(len(a))