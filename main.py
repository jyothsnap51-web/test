print("welcome to the number game")
print("in this game you have to guess a number that is in between 1 and 50 ,you will be having 5 hearts/attempts")
heart=5
z=35
a=int(input("enter you first guess: "))
if a==z:
    heart=1
    print("wow ,you got it right in your first try!")
    print ("heart:",heart)
elif a>z:
    print("you are going too high ,the number is less than  ",a)
elif a<z:
    print("you are going too low ,the number is greater than ",a)
else:
    print("invailid attempt")

b=int(input("enter you second guess: "))
if b==z:
    heart=2
    print("wow ,you got it right in your second try!")
    print ("heart:",heart)
elif b>z:
    print("you are going too high ,the number is less than  ",b)
elif b<z:
    print("you are going too low ,the number is greater than ",b)
else:
    print("invailid attempt")

c=int(input("enter you third guess: "))
if c==z:
    heart=3
    print("wow ,you got it right in your third try!")
    print ("heart:",heart)
elif c>z:
    print("you are going too high ,the number is less than  ",c)
elif c<z:
    print("you are going too low ,the number is greater than ",c)
else:
    print("invailid attempt")

x=int(input("enter you fourth guess: "))
if x==z:
    heart=4
    print("wow ,you got it right in your fourth try!")
    print ("heart:",heart)
elif x>z:
    print("you are going too high ,the number is less than  ",x)
elif x<z:
    print("you are going too low ,the number is greater than ",x)
else:
    print("invailid attempt")

e=int(input("enter you fifth guess: "))
if e==z:
    heart=5
    print("wow ,you got it right in your first try!")
    print ("heart:",heart)
elif e>z:
    print("you are going too high ,the number is less than  ",e)
elif e<z:
    print("you are going too low ,the number is greater than ",e)
else:
    print("invailid attempt")