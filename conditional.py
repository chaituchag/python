num=int(input())
if(num%2==0):
    print("given num is even.")
else:
    print("given num is odd.")    

# program==2

num=int(input("num:"))
if(num>0):
    print("given num is the positive.")
elif(num<0):
    print("given num is the negetive.")
elif(num==0):
    print("num is exactly zero.")
else:
    print("num is not defined.")

num1=int(input("num:"))
num2=int(input("num:"))
if(num1>num2):
    print (f"{num1} is greter than {num2}")
elif(num1<num2):
    print(f"{num2} id greter than {num1}")
elif(num1==num2):
    print("both are equal")
else:
    print("num is not defined")    


## program==4

year=int(input("enter the year:"))
if(year%4==0 and year%100!=0):
    print("given year is the leap")
elif(year%100==0 and year%400!=0):
    print("given year is not a leap")    

#  program==5

marks=int(input("enter the mark:"))
if(marks>90):
    print("mark is A")
elif(marks>80 and marks<89):
    print("grade B")
elif(marks>70 and marks<79):
    print("grade C")
elif(marks>60 and marks<69):
    ("Grade C")
else:
    print("fail")
    

# program==6

num1=int(input("num1:"))
num2=int(input("num2:"))
num3=int(input("num3:"))
if(num1<num2):
    if(num1<num3):
        print(f"{num1} is smalest" )
    else:
        print(f"{num3} is small value")    
elif(num2<num3):
    print(f"{num2} is smalest")
else:
    print(f"{num3} is smalest")


## program==7

vowels=input("enter the word:")
if(vowels=="a" or vowels=="e" or vowels=="i"or vowels== "o" or vowels=="u"):
   print("The given word is vowel")
else:
    print("the given word is consonent")


# program==8


age=int(input("enter the age:"))
if(age<=5):
    print("free for movie")
elif(age>5 and age<18):
    print("fare 100rs")
elif(age>18):
    print("fare 200rs")  

# program==9
      
num1=int(input("num1:"))
num2=int(input("num2:"))
num3=int(input("num3:"))
if(num1+num2>num3 and num1+num3>num2 and num2+num3>num1):
    print("its a valid triangle")
else:
    print("not valid a valid triangle")   
    

# program==10

num=int(input("enter the num:"))
if(num%5==0 and num%11==0):
    print(" divisible by both")
else:
    print("not divisible by both")    

    