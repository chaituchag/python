# progran==1

basket=["apples","bananas","grapes","choclets"]
basket[0]="milk"
basket.pop()
basket.reverse()
basket.reverse()
result=basket[-3:]
print(result)


# # program==2

songs=["song1","song2","song3","song4"]
new_song="song5"
songs.append("song5")
songs.pop(1)
extract=songs[1:]
print(extract)


# # program==3

location=17.3850,78.4867,2.1
latitude,langitude,altitude=location
locate_convert=int(altitude*1000)
print(location)

# # ### program==4

classA={101,102,103,104,105}
classB={103,104,106,107}
both_class=classA&(classB)
both_class2=classA-classB
both_class3=classA|classB
print("common:", both_class,"only A:",both_class2,"union:",both_class3)


## program==5

email=input().split("@")[0]
cap=email.upper()
print(cap)

## program==7

name=input()
rever=name.split()
cha=rever[::-1]
rever_line=' '.join(cha)
print(rever_line)


### program==8

F1={"apple","banana","grapes"}
F2={"grapes","mango","orange"}
common=F1&F2
onlyA=F1-F2
unique=F1|F2
print("common:",common,"onlyA:",onlyA,"unique:",unique)

# ## program==9

movies = [("Inception", 9.0), ("Titanic", 8.8), ("Avatar", 7.9), ("Interstellar", 9.2)]
top_rate=movies[-1:]
three=movies[0:3]
print(top_rate,three,end="")


### program==10
shopping_price=int(input())
discount=int(input())
dicount=shopping_price*0.10
rem=shopping_price-dicount
print(rem)


## program=11

prices = [150, 200, 250, 180, 300, 220]
max=max(prices)
min=min(prices)
difference=max-min
prices.sort()
print(max,min,difference,prices)

## program==13

ratings = [9.0, 8.8, 7.9, 9.2, 8.5]
high_rate=max(ratings)
low_rate=min(ratings)
total=sum(ratings)
average=sum(ratings)//len(ratings)
print(high_rate,low_rate,total,average)