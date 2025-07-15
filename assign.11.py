## program==1


# ch=0
# n=int(input("enter value:"))
# for i in range(0,n+1):
#     ch=ch+i
#     print(ch)

# n=int(input("enter value"))
# val=1
# for c in range(1,n+1):
#     val=val*c
#     print(val)

# n=int(input("enter val "))

# for c in range(0,11):
#     print(n,"*",c,"=",n*c)


# s="python"
# a=""
# for i in s:
#     a=i+a
#     print(a)

numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 13]
even=0
odd=0
for c in numbers:
    if c%2==0 :
        even+=1
    else:
        odd+=1
print(even,odd)
        