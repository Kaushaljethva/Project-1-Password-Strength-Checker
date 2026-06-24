password = input("Enter the Password :- ")

upper = any(char.isupper() for char in password)
num = any(char.isdigit() for char in password)
symboal = any(not char.isalnum() for char in password)

score = 0

if len(password)>=8:
    score+=1

if upper:
    score+=1
if num:
    score+=1

if symboal:
    score+=1


if score<=2:
    print(password , "<-- Password is Weak ")

elif score==3:
    print(password ,"<-- Password is Medium ")
else:
    print(password ,"<-- Password is Strong ")
