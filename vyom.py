print('''Welcome to your personal data collector
                                                ''')
name=str(input("Enter your name: "))
age=int(input("Enter your age: "))
height=float(input("Enter your height: "))
fav_num=int(input("Enter your favourite number: "))
print(''' ''')

print("Name: ",name)
print("Age: ",age)
print("Height: ",height)
print("Favourite number: ",fav_num)
print(''' ''')

print("Here is the information that we collected from you:")
print(''' ''')

print(f"Name: {name} (Type: {type(name)}, Memory Address: {id(name)})")
print(f"Age: {age} (Type: {type(age)}, Memory Address: {id(age)})")
print(f"Height: {height} (Type: {type(height)}, Memory Address: {id(height)})")
print(f"Favourite number: {fav_num} (Type: {type(fav_num)}, Memory Address: {id(fav_num)})")
print(''' ''')

print("Your birth year is approximately: ",2026-age, f"(based on your age of {age})")
print(''' ''')

print("Thank you for using the personal data collector.Goodbye!")
