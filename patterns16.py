n=5
for i in range(n+1):
    for j in range(n-i):
        print(" ",end="")
    for k in range(i):
        print("*",end="")
    print()    

n=5
for i in range(n+1):
    for j in range(n-i):
        print(" ",end="")
    for k in range(i):
        print(k+1,end="")
    print()    

n=3
for i in range(n+1):
    for j in range(n-i):
        print(" ",end="")
    for k in range(i):
        print(chr(65+k),end="")
    print()    

# program==2

n=4
for i in range(n+1):
    for j in range(i):
        print(" ",end="")
    for k in range(n-i):
        print("*",end="")
    print()    

# numbers

n=5
for i in range(n+1):
    for j in range(i):
        print(" ",end="")
    for k in range(n-i):
        print(k+1,end="")
    print()    

# alphabets

n=3
for i in range(n+1):
    for j in range(i):
        print(" ",end="")
    for k in range(n-i):
        print(chr(65+k),end="")
    print()    


# program==3

n=5
for i in range(n+1):
    for j in range(n-i):
        print("  ",end="")
    for k in range(2*i-1):
       print("*",end=" ")
    print()    

# numbers

n=3
for i in range(n+1):
    for j in range(n-i):
        print("  ",end="")
    for k in range(2*i-1):
       print(k+1,end=" ")
    print()    
  
# alphabets

n=3
for i in range(n+1):
    for j in range(n-i):
        print("  ",end="")
    for k in range(2*i-1):
       print(chr(65+k),end=" ")
    print()    


#  program==4

n=4
for i in range(n,0,-1):
    for j in range(n-i):
        print(" ",end="")
    for k in range((2*i-1)):
       print("*",end="")
    print()    

# numbers

n=3
for i in range(n,0,-1):
    for j in range(n-i):
        print("  ",end="")
    for k in range((2*i-1)):
       print(k+1,end=" ")
    print()    

## alphabets


n=3
for i in range(n,0,-1):
    for j in range(n-i):
        print("  ",end="")
    for k in range((2*i-1)):
       print(chr(65+k),end=" ")
    print()    

## program==5

n=3
for i in range(n+1):
    for j in range(n-i):
        print(" ",end="")
    for k in range((2*i-1)):
       print("*",end="")
    print()
o=3
for c in range(n-1,0,-1):
    for l in range(o-c):
        print(" ",end="") 
    for m in range(2*c-1):
        print("*",end="") 
    print()


## numbers


n=2
for i in range(n+1):
    for j in range(n-i):
        print(" ",end="")
    for k in range((2*i-1)):
       print(k+1,end="")
    print()
o=2
for c in range(n-1,0,-1):
    for l in range(o-c):
        print(" ",end="") 
    for m in range(2*c-1):
        print(k-1,end="") 
    print()


# alphabets

n=2
for i in range(n+1):
    for j in range(n-i):
        print(" ",end="")
    for k in range((2*i-1)):
       print(chr(65+k),end="")
    print()
o=2
for c in range(n-1,0,-1):
    for l in range(o-c):
        print(" ",end="") 
    for m in range(2*c-1):
        print(chr(65+k-2),end="") 
    print()


# program==6

# hallow square

n=5
for i in range(n):
    for j in range(n):
        if i==0  or i==4:
           print("*",end=" ")
        elif j==0 or j==4:
            print("*",end=" ") 
        else:
            print(" ",end=" ")    
    print()    

## numbers

n=4
for i in range(n):
    for j in range(n):
        if i==0  or i==3:
           print(j+1,end=" ")
        elif j==0 or j==3:
            print(j+1,end=" ") 
        else:
            print(" ",end=" ")    
    print()

## alphabets

n=3

for i in range(n):
    for j in range(n):
        if i==0  or i==2:
           print(chr(65+j),end=" ")
        elif j==0 or j==2:
            print(chr(65+j),end=" ") 
        else:
            print(" ",end=" ")    
    print()    


#program==7


n=5
for i in range(1,n+1):
    for j in range(1,i+1):
          if i==0 or i==n:
               print("*",end="")  
          elif j==1 or j==i:
               print("*",end="") 
          else:
               print(" ",end="")         
    print() 


# alphabets

n=3
for i in range(1,n+1):
    for j in range(1,i+1):
          if i==1 or i==n:
               print(chr(64+j),end="")  
          elif j==1 or j==i:
               print(chr(64+j),end="") 
          else:
               print(" ",end="")         
    print() 


## numbers

n=4
for i in range(1,n+1):
    for j in range(1,i+1):
          if i==0 or i==n:
               print(j,end="")  
          elif j==1 or j==i:
               print(j,end="") 
          else:
               print(" ",end="")         
    print() 


# program==8


n = 5  
for i in range(n, 0, -1):  
    for j in range(n - i):  
        print("  ", end="")  
    for j in range(1, i + 1):  
        if j == 1 or j == i or i == n:
            print("* ", end="")
        else:
            print("  ", end="")
    print()


## numbers

n = 4 
for i in range(n, 0, -1):  
    for k in range(n - i):  
        print("  ", end="")  
    for j in range(1, i + 1):  
        if j == 1 or j == i or i == n:
            print(j,"", end="")
        else:
            print("  ", end="")
    print()

## alphabets

n = 3  
for i in range(n, 0, -1):  
    for k in range(n - i):  
        print("  ", end="")  
    for j in range(1, i + 1):  
        if j == 1 or j == i or i == n:
            print(chr(64+j),"", end="")
        else:
            print("  ", end="")
    print()



