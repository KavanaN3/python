fruits=["apple","banana","orange"]
my_tuple=tuple(fruits)
my_sets=set(fruits)
print(fruits)
print("Tuple:",my_tuple)
print(my_sets)
try:
    my_tuple+=("grapes",)
    print(my_tuple)
except TypeError:
    print("error")
        
my_sets.add("watermelon")    
print(my_sets)






fruits={"apple","banana","orange"}
friends={"harshi","orange","aru"}
fruits.discard("apple")
t=fruits - friends
print(t)




age = 61


if age < 5:
    print("buss pass is free")
elif age >= 60:
    print("senior citizen free")
else:
    print("pay full price")        

items=("kalu","menasu","sopu","annu","tarakari")
items2=("jj","uu")
items3=items+items2
print(items3)
print(items[1:3])
try:
    items[0]="grapes"
except TypeError:
    print("error")
    



gender = input("gender>>")
age=int(input("age>>"))

if gender == "female":
    print("ticket is free")
else:
    if age < 5:
        print("ticket is free")
    elif age <= 12:
        print("you are child")    
    elif age >=60:  
        print("you are senior citizen")
    else:
        print("you are pay full fare")    
        
                