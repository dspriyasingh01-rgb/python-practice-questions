def inch_to_cms(inch):
    cms = inch * 2.54
    return cms

n = int(input("enter value in inches:"))

print(inch_to_cms(n))