# name = "Eric"
# lastname ="John"
# fullname = f"{name} {lastname}"
# print(f"Hello {fullname.title()}, Would you like to learn Python today! -- title()")
# print(f"Hello {fullname.lower()}, Would you like to learn Python today! -- lower()")
# print(f"Hello {fullname.upper()}, Would you like to learn Python today! -- upper()")

# famous_person = "Albert Einstein"
# message = f"{famous_person} once said, \"A person who never made a mistake never tried anything new.\"" 
# print(message)

# print(" \nName:\n\t\tJigar\n\t\tDoshi ")
# bicycles = ["trek", "cannondale", 1 , 2 ]
# print(bicycles[-4])

# names = ["Jigar", "Purav", "Pratik", " Viral"]
# print(f"{names[0].upper()}\n{names[1].lower()}\n{names[2].title()}\n{names[3].lstrip()}" )

# print(f"{names[3].strip()} wont be able to make it to dinner ")
# names[3] = "JJJ"

# print(f"{names} are comming to dinner now " )
# names.insert(0, "Payal") 
# names.insert(2, "Parita")
# names.append("Harshal")
# print(f"{names} are comming to dinner now " )

# print("Table for only 2 is available")
# print( f"{names.pop()} sorry table is not available")
# print( f"{names.pop()} sorry table is not available")
# print( f"{names.pop()} sorry table is not available")
# print( f"{names.pop()} sorry table is not available")
# print( f"{names.pop()} sorry table is not available")

# print( f"{names} you are still invited ")
# del names[1]
# del names[0]
# print(names)

# cars = ['bmw', 'audi', 'toyota', 'subaru']
# print(sorted(cars, reverse=True))
# print(cars)
# cars.sort()
# print(cars)


# for car in cars:
#     print(f"I would like to buy {car}")
# print("I really love cars")

# even_numbers = list(range(2, 24, 2))
# print(even_numbers)

# square = [] 
# for val in range(1, 11):
#     square.append(val ** 2)
# print(square)

# squares=[ value ** 2 for value in range(1,11)]
# print(squares)

# print("exercise 4-3")
# for val in range(1,21):
#     print(val)

# print("exercise 4-5")

# numbers = list(range(1, 1000001))
# print(min(numbers))
# print(max(numbers))
# print(sum(numbers))

# print("exercise 4-6")
# odd_numbers = list(range(1,20,2))
# print(odd_numbers)

# print("exercise 4-7")
# multiples_of_3 = [val * 3 for val in range(1,11)]
# print(multiples_of_3)

# print("exercise 4-8")
# cubes = [val ** 3 for val in range(1,11)]
# print(cubes)

players = ['charles', 'martina', 'michael', 'florence', 'eli']
#print(players[1:4])
print(players[-2:])
for val in range(-4,1):
    print(players[val])

for player in players[1:3]:
    print(player.title())

dimensions = (50,20)
print(dimensions)

cars = ['bmw', 'audi', 'toyota', 'subaru']
for car in cars:
    if car == "bmw":
        print(car.upper())
    else:
        print(car.title())


users = ["Jigar", "purav", "Pratik", "admin"]

for user in users:
    if user == "admin":
        print(f"Hi {user}, would you like to know the status report")
    else:
        print(f"Hi {user}, Good Morning!")

users = []
if users:
    print(users)
else:
    print("We need to add users")

numbers = list(range(1,10))
for num in numbers:
    if num == 1:
        print(f"{num}st")
    elif num == 2:
        print(f"{num}nd")
    elif num == 3:
        print(f"{num}rd")
    else:
        print(f"{num}th")


rivers_0 = {"Nile" : "Egypt",   "Abc" : "xz"} 
rivers_1 = {"Ganga": "India",   "jjj" : "kkk"}
rivers_2 = {"Thames": "London", "lll" : "ppp"}

list_rivers = [rivers_0, rivers_1, rivers_2]
for rivers in list_rivers:
    for river in rivers:
        print(f"{river} flows in {rivers[river]}.")

# for river, country in rivers.items():
#     print(f"{river} flows in {country}")
# for river in rivers:
#     print(f"{river}")
# for country in rivers.values():
#     print(f"{country}")

names = ["Sam", "Tom", "Hank", "Jigar", "Purav", "Pratik"]
fav_language = {"Jigar": "Python",
                "Purav": "Cpp",
                "Pratik":"Cobol"}
for name in sorted(names):
    if name in fav_language.keys():
        print( f"{name}'s fav language is {fav_language[name]}")
    else:
        print(f"{name}, please take the poll")
          
message = input("Tell me something! ")
print(message)

# prompt = "If you tell us who you are, we can personalize the messages you see."
# prompt += "\nWhat is your first name? "

# name = input(prompt)
# print(f"\nHello, {name}!")

def FunctionName(args):
    print(f"Hello {args}!")

FunctionName("Jigar")
    
from pizza import make_pizza as mp

mp(16, 'Onion', 'Green Pepper')
mp(12, 'Jalapeno', 'PineApple')



