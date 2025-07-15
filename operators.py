# program==1

a=int(input("enter the num:"))
b=int(input("enter a num: "))
print([a+b,a-b,a*b,a/b,a//b,a%b,a**b])

# program==2

a=int(input("enter the num:"))
b=int(input("enter a num: "))
print([(a==b,a!=b,a>b,a>=b,a<b,a<=b)])

# program==3
a=True
b=False
print([(a and b,a or b,not a,not b)])

# program==4
# Test case=1

a=[1,2,3]
b=[1,2,3]
print([a is b,a is not b])

# Test case=2
a=42
b=42
print([a is b,a is not b])

# program==5
test case=1

string="python"
char="t"
print([char in string,char not in string])

# Test case=2

string="hello"
char="z"
print([char in string,char not in string] )

# program==6

# Test case=1

L=[1,2,3,4]
x=5
print([5 in L,5 not in L])

# Test case=2

L = ["apple", "banana", "cherry"]  
x = "banana"  
print([x in L,x not in L])

# program==7

a=5
b=8
num1=a*(b%a)
num2=(a+b)/(b-a)//2
num3=a**2+b**3
print(num1,num2,num3)

# program==8

x = 12
y = 8
z = 15
set=(x,y,z)
print([x>y and y>x,(x in (x,y,z)) ,(z is not set)])


## progfram==11

s= "racecar"
sub = "car"
rev=sub[::-1]
print([sub in s,rev in sub ,(s.startswith(sub)and s.endswith(sub))])

