# # numbers = [5,2,1,3,7]
# # for i in numbers:
# #     if numbers.count(i)>1:
# #         print(i)
# #         break
# # print("no repesting number")

# #     # program==2

# # string="swiss"
# # for i in string:
# #     if  string.count(i)<=1:
# #        print(i)
# #        break
 
# # #test case=2

# # for i in s:
# #     if s.count(i)>1:
# #         print("no unique values")
# #         break
# #     else:
# #         print(i)    
# #     break    

# # # program==3

# # num= [10, 21, 34, 45, 9, 12]
# # e=0
# # o=0
# # a=[]
# # b=[]
# # for i in num:
# #     if i%2==0:
# #         a.append(i)
# #         e+=1

# #     else:
# #         b.append(i)
# #         o+=1  
# # print(max(b))          

# # # test =2

# # num=[2,4,6,8]
# # s=[]
# # for i in num:
# #     s.append(i)
# #     if i%2==0:
# #         print("no odd number")    
# #     else:
# #         print("odd")
        

# # # program==4

# # n=int(input("enter num :"))
# # for i in range(1,n+1):
# #     if i%3==0 and i%5==0:
# #         print(i)

# # # program==5

# # sen = "hello world python"
# # for i in sen.split():
# #     if i in sen:
# #         print(i[::-1],end=" ")
    

# # # program==6

# # n= input()
# # for i in n.split():
# #     if i==n[::-1]:
# #         print("it is poli")
# #     else:
# #         print("not a poli")    



# #     # program==9

# # num = [1, 3, 2, 3, 4, 1, 3, 2, 2]
# # b=[]
# # for i in num:
# #     # if num.count(i)>2
# #          b.append(i)
# #          print(min(b))
# #          break
# b=input()
# count={}
# for i in b:
#     if i in count:
#         count[i]=count[i]+1
#     else:
#         count[i]=1
# print(count)
# for i in b:
#     if count[i]==2:
#         print(i)  
#         break  


# x=1
# while x<=5:
#     print("chag ", end="")
#     k=1
#     while k<=4:
#         print("chaganti", end="")
#         k=k+1
#     x=x+1
#     print()    

# ch=1
# while ch<=5:
#     print("ram",  end=" ")
#     bh=1
#     while bh<=4:
#         print("sita", end=" ")
#         bh=bh+1
#     ch=ch+1
#     print()


# for i in range(10):
#     for k in range(10-i):
#         print("   ",end="")
#     for j in range(i):
#         print("@",end=" ")
#     print()
# n=int(input())
# count=[]
# for i in range(n):
#     for j in range(i+1):
#      count[i]=count[i+1]  
#     print("*",count[i])
#     print()

