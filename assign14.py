#program==1

def ch(n):
   i=1
   while i<n+1:
    print(i)
    i=i+1
n=int(input("num:"))
ch(n)

# program==2

def ch(n):
  i=2
  while i<=n:
    print(i)
    i=i+2
n=int(input("num:"))  
ch(n)  

#progrm==3

def ch(n):
    i=1
    sum=0
    while i<=n:
        print(i)
        sum=sum+i
        i=i+2
    print(sum)
n=int(input("num:"))
ch(n)

# program==4

def ch(num):
    b=[]
    i=0
    count=0
    while num!=0:
       a=num%10
       b.append(a)
       i=i+1
       num=num//10
       if num in b:
           count=count+1
    print(b.count(5))
num=int(input("num:"))
ch(num)
          
#program==5

num=5793
i=0
b=[]
while num>0:
    a=num%10
    b.append(a)
    num=num//10
print(max(b))

# program==6

def ch(n):
    word={0:"zero",1:"one",2:"two",3:"three",4:"four",5:"five",6:"six",7:"seven",8:"eight",9:"nine"}
    i=1
    while n>0:
       a=n%10
       print(word[a])
       n=n//10
       i=i+1
n=int(input("num:"))
ch(n)


# program==7

def ch(n):
   i=0
   sum=1
   while i<n+1:
      a=n%10
      sum=a*sum
      n=n//10
      i=i+1
      print(sum)
n=int(input("num:"))
ch(n)


# program==8


def ch(n): 
   b=[]
   i=0
   while n>0:
     a=n%10
     b.append(a)
     i=i+1
     n=n//10
     if n in b:
        print("count of zero's:",b.count(0))
   print(b)
n=int(input("num:"))
ch(n)

# program==10

def ch(a,b):
   i=0
   while b>0:
     c=a%b
     print(c) 
     i=i+1
     a=b
     b=c
   else:
    print("gcd of ",a) 
a=int(input("num:"))
b=int(input("num:"))   
ch(a,b)