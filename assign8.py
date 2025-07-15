# # program==1

# word=input()
# if(word==""):
#     print("empty string")
# else:
#     print("not empty")    


#    #  program==2
# vowels=("a","e","i","o","u")
# char=input()
# if(char.startswith(vowels)):
#         print("its stars with vowel")
# else:
#     print("kkkkkkkk")        

# #program==3

# word=input()
# word=len(word)
# if((word<=5)):
#     print("length less than 5")
# else:
#     print("length is more  than 5")

# # progarm==4

# name=input()
# word=len(name)
# if(word<=1):
#     print("it contains one")
# else:
#     print("its contains more than one")  

# # program==5
# sen=input()
# if((sen.isalpha())):
#     print("its  contains alphabets")
# else:
#     print("it contains non alphabet char")    
    
# # program==7

# word=input()
# sen=word.upper()
# sen2=word.lower()
# if(sen==word):
#     print("its in upper case")
# elif(sen2==word):
#     print("its in lower case")
# else:
#     print(" its in mixed case")    

# # program==6


# email=input()
# if(email in "@" or ""):
#     print("its valid")
# else:
#     print(" not valid")

# # program==8

# word=input()
# sen=word.endswith('ing')
# if(sen==True):
#     print("its end with --ing--")
# else:
#     print("its not end with ---ing--")    

# # program==9

# word1=input()
# word2=input()
# if(word1==word2):
#     print("equal")
# else:
#     print("not equal")    

# # program==10

# name=input()
# polin=name[::-1]
# if(polin==name):
#     print("its polindrom")
# else:
#     print("not polindrom")    

j_angry=bool(input())
s_angry=bool(input())
if(j_angry==s_angry):
    print("both angry in trouble")
elif(j_angry & s_angry):
    print("not angry not in trouble")    
