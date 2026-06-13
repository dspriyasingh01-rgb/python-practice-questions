m1 = int(input("enter your marks here:"))
m2 = int(input("enter your marks here:"))
m3 = int(input("enter your marks here:"))

total_percentage = ((m1+m2+m3)/300)*100

if (total_percentage>=40 and m1>32 and m2>32 and m3>32):
    print("you are pass")
    print("percentage",total_percentage)
else:
    print("you are fail")
    print("percentage",total_percentage)

