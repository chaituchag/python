# program==1

time=float(input("enter th time :"))

if(float(time>5) and float(time<11.59)):
    print("morning mode :")
elif(float(time>17.00)and float(time<21.59)):
    print("evening mode")    
elif(time>22.00 and time<4.59,time.split(":")):
    print("night mode")
else:
    print("day mode")    

# program==2

msg=input()
if(msg.startswith("hello")):
    print("how can i help you")

# test=2

msg=input()
if( msg.endswith("?")):
    print("fetching wheather details.....")

# program==3

sen=input()
if(sen=="bank"):
    print("important")
elif(sen=="Hr"):
    print("work")    
else:
    print("notification")    

# program==4

pas=(input("enter pascode:"))
if(pas[0]=="9"):
    print("adimin access granted")
elif(pas[0]=="0" or pas[0]=="1"):
    print("user access granted")   
elif(pas[-1]=="0"):
    print("guest access granted")  

# program==5

mugic=input()
if(mugic=="pop"or mugic=="edm"or mugic=="dance"):
    print("party mode")
elif(mugic=="jazz"or mugic=="classical"or mugic=="acoustic"):
    print("relax mode")
elif(mugic=="rock"or mugic=="hip-hop"or mugic=="metal"):
    print("workout mode")    
else:
    print("some other mode") 

# program==6

email=input()
if(email in "leave"or email in "holiday" or email in "vacation"):
    print("out of office")
elif(email in "urgent"or email in "ASAP"):
    print("urgent response")  
elif(email in "help"or email in "question" or email in "support"):
     print("general enquiry")
else:
    print("no action needed")     


# program==7

f=int(input())
s=int(input())
ac=input("on or off: ")
if(f<=20 and s<60):
    print("eco mode")
elif(s>100 ):
    print("sport mode")
elif(ac=='off' and s>60 and s<100) :
    print("comfort mode")  

# program==8
obj=input()
time=int(input())
if(obj in "person" and time<24):
   print("intruder detecter")
elif(obj in "dog"or obj in "cat" and time<15):
   print("animal detected")
   
