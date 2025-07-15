# # program==1

# def chag(n):
#     i=1
#     sum=0
#     while i<=n:
#        sum=sum+i
#        i=i+1
#     print(sum)
#     print()
# chag(5)   

# #program==2

# n=int(input("num:"))
# i=1
# ch=0
# while n!=0:
#     n=n//10
#     ch=ch+1
# print(ch) 
# print()

# #program=3

# n=int(input("number:"))
# nr=0
# while n!=0:
#     b=n%10
#     nr=nr*10+b
#     n=n//10
# print(nr)
# print()
    
# # program==4

# n=int(input("num:"))
# b=n
# ch=0
# while n!=0:
#     a=n%10 
#     ch=ch*10+a
#     n=n//10
# print(ch)
# if b==ch:
#     print("yes") 
# else:
#     print("no")  


# # program==5

def ch(n):
  while n!=0:
    b=n%10
    n=n//10
    print(b)
n=int(input("num:"))
ch(n)    

# # program==6
# def ch(n):
#     sum=0
#     i=1
#     while i<=n:
#        b=n%10
#        sum=sum+b
#        n=n//10
#        print(sum)
# n=int(input("num:"))
# ch(n)    


# # program==7

# even=[]
# odd=[]
# i=0
# while i<6:
#     i=i+1
#     if i%2==0:
#         even.append(i)
#     else:
#         odd.append(i)  
# print("even digits",len(even))        
# print("odd digits",len(odd))

# # program==8

# def ch(num):
#   fact=1
#   while num!=0:
#       fact=fact*num
#       num=num-1
#   print(fact)
# num=int(input("num:"))
# ch(num)

# # program==9

# def ch(base,ex):  
#   while True:
#     value=base**ex
#     print(value)
#     break
# base=int(input("base:"))
# ex=int(input("ex:"))
# ch(base,ex)



# # program=10

# def ch(num): 
#   i=1
#   while i<11:
#     print(n,"*",i,"=",i*n)
#     i=i+1
# num=int(input("num"))
# ch(num)



# a=[2,34,116,768]
# b=[]
# n=int(input())
# i=0
# while i<len(a):
#     vale=a[i]
#     b.append(vale)
#     if(n==vale):
#         print("yes")
#         break
#     i=i+1
# else:
#     print("no")

# a=[11,23,34,56,7,8,90]
# n=int(input("num:"))
# i=0
# while i<len(a):
#     c=a[i]
#     if n==c:
#       print("yes")
#       break
#     i=i+1
# else:
#       print("no")
  