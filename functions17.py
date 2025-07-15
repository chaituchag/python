# program==1

def check_even_odd(n):
    if n%2==0:
        print("even")
    else:
        print("odd")
n=10              
check_even_odd(n)  

# program==2

def sum_natural(n):
    i=0
    sum=0
    while i<n:
      i=i+1
      sum=i+sum
    print(sum)
sum_natural(5)
        

# program==3

def find_max(a,b,c):
    if a>b:
        print(a,"is gretest")
    elif a>c:
        print(a,"a is greatest")
    else:
        print(c,"is greatest")
a=int(input("num a:"))
b=int(input("num b:"))
c=int(input("num c:"))       
find_max(a,b,c)

# program==4

def count_vowels():
   count=0
   i=0
   for i in t:
    if i in ["a","e","i","o","u"]:
        count=count+1
   print(f"vowels occured :{count}")
t=input("name:") 
count_vowels () 
    

# program==5

def table(n):
    i=0
    for i in range(1,10+1):
        c=n*i
        print(n,"*",i,"=",c)
table(3)    


# program==6

def prime(n):
  for i in range(2,n):
    if n%i==0:
       print(f"{n} not prime number")
    else:
        print(f"{n} prime number") 
    break            
n=int(input("num:"))        
prime(n)   

# program==7 

def str():
  string=input("name:")
  c=""
  for i in string:
    c=i+c
  print(c)
str()
    

# program==8

def fact():
  num=int(input("num"))
  i=0
  fact=1
  for i in range(1,num+1):
    fact=i*fact
    i=i+1
  print(fact)
fact()


# program==9

def poli():
 st=input("name:")
 c=""
 for i in st:
    c=i+c
 if c==st:
   print("True")
 else:
     print("false")
poli()


# program==10

def count():
  num=int(input("num"))
  count=0
  while num!=0:
     num=num//10
     count+=1
  return count
print(count())


# program==11

def leap():
   year=int(input("year:"))

   if year%400==0 and year%100!=0:
    print("true")
   elif year%4==0:
        print("ture")
   else:
    print("not a leap")
    return year
print(leap())

# program==12


