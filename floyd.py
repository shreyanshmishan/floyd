n=int(input("how much rows do you want: "))
number=1
print("floyd's triangle")
for i in range(1,n+1):
    for j in range(1,i+1):
        print(number,end='')
        number=number+1
    print()