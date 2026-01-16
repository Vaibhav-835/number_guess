import random
num = random.randint(1, 100) 
#n=int(input("guess the number:"))
attempts=0
while True:
    n=int(input("guess the number:"))
    attempts=attempts+1
    if n<num-10:
        print("too low")
    elif num-10<n<num:
        print("low")
    elif num<n<num+10:
        print("high")
    elif n>num+10:
        print("too high")
    elif n==num:
     print("you guess right")
     print("numer of attempts is:",attempts)
     break
