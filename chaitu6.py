# ## program==1

# alice_followers=int(input("enter the number of fllowers:"))
# bob_followers=int(input("enter the numbewr of fllowers:"))
# a=alice_followers>bob_followers
# b=alice_followers<bob_followers
# c=alice_followers==bob_followers
# ans=(a,b,c)
# print(ans)

# # program==2


# vip_list = ["Elon", "Bill", "Steve", "Sundar"]  
# person = "Sundar"  
# print(person in vip_list)

# # program==3

# car_battery=int(input("enter the battery percentage:"))
# exceed=car_battery>=60
# print(exceed)

# # program==4

# user_sub=int(input("enter the hours:"))
# upgrade=user_sub>=200
# print(upgrade)

# # program==5

# mutual_friends = ["John", "Emma", "Sophia"]  
# person = "Emma"
# print(person in mutual_friends)

# # program==6

# installed_apps = ["WhatsApp", "Facebook", "Instagram"]
# print("Whatsapp" and "Instagram" in installed_apps) 

# # program==7

# user=int(input("enter points:"))
# premium=user>5000
# sub="free"
# print( premium or sub=="free")

# # program==8

# blacklisted_devices = ["iPhone 6", "Samsung J7", "Nokia 3310"]  
# device = "iPhone 12"
# print(device not in blacklisted_devices )

# # program==9

# user1=("iphone12",2020)
# user2=("iphone14",2022)
# tup=(user1>user2,user2>user1,user1==user2)
# print(tup)

# # program==10

# password = "Pass@word123" 
# special="!@#$%^&*"
# check=special in password
# print(check)

a=int(input())
b=int(input())
c=int(input())
if(a>b):
   if(a>c):
      print(a,"greter value")
   else:
     print (c,"greter value") 
else:
   if(b>c):   
      print(b,"greater")    
   else:
      print(c,"greater")