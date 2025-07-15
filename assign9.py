

# program==1

b=[]
c=[1,2,3]
if(c!=b):
    print("it contains elements")
elif(c==b):
    print("empty list")

# program==2

num=input("enter the num:")
num1=num.isdigit()
if(num1==True):
    print("its contains digit")
else:
    print("its contains non digits")

# program==3

data=input("enter :")
data2={"name":"Alice","age":25}
if(data in data2):
    print("key exits")
else:
    print("key not exist")

# program==4

list1=[1,2,3]
list2=[1,2,3]

if(list1!=list2):
    print("list are not equal")
elif(list1==list2):
    print("list are equal")
    
## test case==2
list1=[1,2,3]
list2=[1,2,3]
rev=list1.reverse()
if(rev==list2):
    print("lists are equal")
else:
    print("list are not equal")

# program==5

chars=input("enter :")
L=len(chars)
if(L<=5):
    print("short")
elif(L>5 and L<=10):
    print("medium")
else:
    print("long")


# program==6

list1=[1,2,3,4]
lis=list(set(list1))
if(lis==list1):
    print("no duplicate found")
elif(lis!=list1):
    print("it duplicate found")  
  
 #test case=2

c=[1,2,3,4,5,4,3]
b=list(set(c))
if(b!=c):
    print("it contains dupilicate")
else:
    print("no dupilicate found")

## program==7

pas=input()
char1=len(pas)
# sp=("@","!","#")
if(pas  in "1" or pas   in "2" or pas   in "3" or pas   in "4" or pas   in"5" and pas   in "@" or pas   in "!" or pas   in "#"):
   print("invalid pass")
elif(char1<8):
        print( " invalid password")
else:
    print("valid pass")    

# program==8
# c=input("Enter the key : ")
d={"name":"jhon","age":35}
c=3
if(c in d.values()):
    print("value exists")
else:
    print("value does not exists")    

