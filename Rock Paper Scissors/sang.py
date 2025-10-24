import random
choices="sang","kaghaz","gheiche"
c_score=0
x_score=0
for i in range(5):
    computer=random.choice(choices)
    x=input(f"please enter : ",choices)
    if x == computer:
        print("equal")
        print(f"computer choose : ",computer)
    elif x=="sang" and computer=="gheiche":
        print("yow beat computer ")
        x_score+=1
        print(f"computer choose : ",computer)
    elif x=="sang" and computer=="kaghaz":
        print("computer beat you !")
        c_score+=1
        print(f"computer choose : ",computer)
    elif x =="gheiche" and computer=="kaghaz":
        print("you beat computer ")
        x_score+=1
        print(f"computer choose : ",computer)
    elif x=="gheiche" and computer=="sang":
        print("computer beat you ")
        c_score+=1
        print(f"computer choose : ",computer)
    elif x=="kaghaz" and computer=="gheiche":
        print("computer beat you ")
        c_score+=1
        print(f"computer choose : ",computer)
    elif x=="kaghaz" and computer=="sang":
        print("you beat computer")
        x_score+=1
        print(f"computer choose : ",computer)


if c_score==x_score:
    print("draw!")
elif c_score>x_score:
    print("computer win")
    print(f"your score",x_score)
    print(f"computer score :",c_score)
else:
    print("you win")
    print(f"your score :",x_score)
    print(f"computer score :",c_score)



    #code by Mohammad taha Farashi