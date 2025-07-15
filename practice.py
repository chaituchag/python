## program==1

# def mul(a,b):
#     c=a*b
#     return c
# print(mul(4,5))

## program==2

# def hour(min):
#     return min*60
# print(hour(5))

## program==3

# def wish(c):
#     return f"hello {c}!"
# print(wish("chaitu"))

# ## program==4

# def diff1(a):
#     return a-n
# def diff2(b):
#     c=n2-b
#     double=c*2
#     return double
# n=int(input("num:"))
# n2=int(input("num2:"))
# print(diff1(21))
# print(diff2(21))

##program==5

# def bill_tip(a,b):
#     tip=a/b
#     tot=a+tip
#     return tot
# print(bill_tip(100,10))

## program==6

# def ch(m):
#   re="" 
#   for i in m:
#     if i not in "aeiou":
#         re+=i
#   return re      
# print(ch("hello"))   

##program==7

# def even(n):
#   if n%2==0:
#     return True
#   else:
#     return False
# print(even(4))    

## program==8

def count(n):
    sum=0
    while n>0:
        n=n//10
        sum=n%10
    return sum
count(1234)    