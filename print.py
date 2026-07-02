# printing

print ("good morning antony")

print ("nairobi milimani is where most kenyans pay most rent")


#variables
name = "antony "
age = 60
height = 6.0
is_developer = True

print (type(name))
print (type(age))

# python
name = "antony "   # string
age = 25           # int
rating = 4.5       # float
is_active = True   # bool
nothing = None     # none

# check the type
print (type(name))
print (type(age))


## string operation

first = "antony"
last = "tulla"


full = first + " " + last
greeting = f"hello, {first}!"


print (full)
print(greeting)

print( full )
print(full.upper())
print( full.lower())
print( len(full))
print( full.strip())
print( full.replace ("antony", "tony"))
print (full.split (" "))

## 5. numbers and math
# python

x = 10
y = 3

print(x+y)
print(x-y)
print(x*y)
print(x/y)
print(x//y)
print(x%y)
print (x ** y)

#user input 
occupation = input("whats is your occupation?")
print(f"helo, {occupation}!")

years = int(input("how many years of work experience? "))
print(f"my occupation is {occupation} and i have worked for {years} years")

#conditionals
age = 20 

if age >= 18:
    print("you can enter the venue")
elif age == 17:
    print("almost there!")
else:
    print("too young")

#logical operation
#and both must be True
#or atleaste one must be true 
#not flips the value 

#python
venues = ["brew bistro", "alchemist","the kiza","k1 flea market"]

print(venues[0])
print(venues[-1])
print (venues[1:3])

#adding items
venues.append("galileo lounge")   # adds to the END of the list
print(venues)

venues.insert(1, "geko")          # inserts at index 1 (position 2)
print(venues)


#removing items
venues.remove("alchemist")
print(venues)
venues.pop()
print(venues)
venues.pop(0)
print(venues)
del venues[1]
print(venues)