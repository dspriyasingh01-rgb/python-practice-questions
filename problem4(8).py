def sum(n):
    if(n==1):
        return 1
    a = sum(n-1)+n
    return a

n = int(input("enter the number:"))
print(sum(n))