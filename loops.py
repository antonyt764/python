# ============================================================
#                     PYTHON LOOPS - FULL REVISION
# ============================================================


# ============================================================
# 1. FOR LOOP - BASICS
# ============================================================

# looping over a list
# venues = ["brew bistro", "alchemist", "the kiza", "k1 flea market"]

# for venue in venues:
#     print(venue)

# # looping over a string (each character)
# for letter in "antony":
#     print(letter)

# # looping over a tuple
# colors = ("red", "green", "blue")

# for color in colors:
#     print(color)

teams =["senegal","morroco","chad","mali"]

for team in teams:
    print(team)

colors = ("red","pink","yellow")

for color in colors :
    print( color)




# ============================================================
# 2. RANGE
# ============================================================

# range(stop) - starts at 0
# for i in range(5):
#     print(i)          # 0 1 2 3 4

# range (stop) - starts at 0
for i in range (6):
    
 print(i)


# # range(start, stop)
# for i in range(1, 6):
#     print(i)          # 1 2 3 4 5

for i in range(3, 7):
    print(i)

# # range(start, stop, step)
for i in range(0, 20, 5):
    print(i)          # 0 5 10 15
    
for  i in range (1,10,2):
    print (i)

# # counting DOWN with a negative step
for i in range(10, 0, -1):
    print(i)          # 10 9 8 7 6 5 4 3 2 1
    
for i in range(20,0, -2 ):
    print (i)


# ============================================================
# 3. ENUMERATE - loop with index
# ============================================================

# venues = ["brew bistro", "alchemist", "the kiza"]

# for index, venue in enumerate(venues):
#     print(index, venue)
# # 0 brew bistro
# # 1 alchemist
# # 2 the kiza

# cars = ["range ","mazda ","toyota ","landrover "]
# for index, car in enumerate(cars):
#     print(index, car)

currencies = [ "pesos","yen","shilings","euros"]
for index , currency in enumerate(currencies):
    print(index,currency)

# # start the index at 1 instead of 0
# for index, venue in enumerate(venues, start=1):
#     print(index, venue)
# # 1 brew bistro
# # 2 alchemist
# # 3 the kiza


# ============================================================
# 4. ZIP - loop over TWO lists at the same time
# ============================================================

# names  = ["antony", "brian", "cate"]
# scores = [88, 92, 75]

# for name, score in zip(names, scores):
#     print(f"{name} scored {score}")
# # antony scored 88
# # brian scored 92
# # cate scored 75


# ============================================================
# 5. LOOPING OVER A DICTIONARY
# ============================================================

# person = {"name": "antony", "age": 25, "city": "nairobi"}

# # keys only (default)
# for key in person:
#     print(key)

# # values only
# for value in person.values():
#     print(value)

# # keys AND values together
# for key, value in person.items():
#     print(f"{key}: {value}")
# # name: antony
# # age: 25
# # city: nairobi


# ============================================================
# 6. NESTED LOOPS - a loop inside a loop
# ============================================================

# rows = [1, 2, 3]
# cols = ["A", "B", "C"]

# for row in rows:
#     for col in cols:
#         print(f"{row}{col}", end="  ")
#     print()   # new line after each row
# # 1A  1B  1C
# # 2A  2B  2C
# # 3A  3B  3C

# # practical example: multiplication table
# for i in range(1, 4):
#     for j in range(1, 4):
#         print(f"{i} x {j} = {i*j}")
#     print("---")


# ============================================================
# 7. WHILE LOOP
# ============================================================

# basic while loop
# count = 0

# while count < 5:
#     print(count)
#     count += 1        # IMPORTANT: always update the counter or it loops forever

# # while loop - user keeps guessing
# secret = "nairobi"

# guess = input("guess the city: ")

# while guess != secret:
#     print("wrong, try again!")
#     guess = input("guess the city: ")

# print("correct!")


# ============================================================
# 8. BREAK - exit the loop early
# ============================================================

# break in a for loop
# venues = ["brew bistro", "alchemist", "the kiza", "k1 flea market"]

# for venue in venues:
#     if venue == "the kiza":
#         print("found it! stopping.")
#         break
#     print(venue)
# # brew bistro
# # alchemist
# # found it! stopping.

# # break in a while loop - infinite loop made safe
# count = 0

# while True:             # loops forever unless broken
#     print(count)
#     count += 1
#     if count == 5:
#         break           # exits the loop when count hits 5


# ============================================================
# 9. CONTINUE - skip current iteration, keep going
# ============================================================

# skip odd numbers, only print even
# for i in range(10):
#     if i % 2 != 0:
#         continue        # skip this iteration
#     print(i)
# # 0 2 4 6 8

# # skip a specific item in a list
# venues = ["brew bistro", "alchemist", "the kiza", "k1 flea market"]

# for venue in venues:
#     if venue == "alchemist":
#         continue        # skip alchemist
#     print(venue)
# # brew bistro
# # the kiza
# # k1 flea market


# ============================================================
# 10. PASS - do nothing (placeholder)
# ============================================================

# for i in range(5):
#     if i == 3:
#         pass            # do nothing, just a placeholder
#     print(i)
# # prints 0 1 2 3 4 — pass doesn't skip, it truly does nothing


# # ============================================================
# # 11. ELSE ON A LOOP
# # ============================================================

# # the else block runs ONLY if the loop finished WITHOUT hitting break

# # example 1 - else runs (no break happened)
# for i in range(5):
#     print(i)
# else:
#     print("loop finished normally")

# # example 2 - else does NOT run (break happened)
# for i in range(5):
#     if i == 3:
#         break
#     print(i)
# else:
#     print("this will NOT print because break was hit")

# # real use case: searching for something
# names = ["antony", "brian", "cate"]

# for name in names:
#     if name == "diana":
#         print("found diana")
#         break
# else:
#     print("diana was not found")   # runs because break never triggered


# # ============================================================
# # 12. LIST COMPREHENSION - short loop that builds a list
# # ============================================================

# normal loop to build a list
# squares = []
# for i in range(1, 6):
#     squares.append(i ** 2)
# print(squares)   # [1, 4, 9, 16, 25]

# # same thing as a list comprehension (one line)
# squares = [i ** 2 for i in range(1, 6)]
# print(squares)   # [1, 4, 9, 16, 25]

# # with a condition (filter)
# even_squares = [i ** 2 for i in range(1, 11) if i % 2 == 0]
# print(even_squares)   # [4, 16, 36, 64, 100]

# # uppercase all venue names
# venues = ["brew bistro", "alchemist", "the kiza"]
# upper_venues = [v.upper() for v in venues]
# print(upper_venues)   # ['BREW BISTRO', 'ALCHEMIST', 'THE KIZA']


# # ============================================================
# # 13. LOOPING WITH INDEX MANUALLY (old style - use enumerate instead)
# # ============================================================

# venues = ["brew bistro", "alchemist", "the kiza"]

# for i in range(len(venues)):
#     print(i, venues[i])
# # still works but enumerate() is cleaner


# # ============================================================
# # 14. COMMON MISTAKES
# # ============================================================

# # MISTAKE 1: modifying a list while looping over it
# venues = ["brew bistro", "alchemist", "the kiza"]
# # BAD:
# # for venue in venues:
# #     venues.remove(venue)   # unpredictable results

# # GOOD: loop over a copy
# for venue in venues[:]:
#     if venue == "alchemist":
#         venues.remove(venue)

# # MISTAKE 2: forgetting to update the counter in while (infinite loop)
# # count = 0
# # while count < 5:
# #     print(count)
# #     # forgot count += 1  <-- loops forever!

# # MISTAKE 3: off-by-one with range
# for i in range(5):      # goes 0,1,2,3,4 — NOT 1 to 5
#     print(i)

# for i in range(1, 6):   # goes 1,2,3,4,5
#     print(i)


# ============================================================
# QUICK REFERENCE SUMMARY
# ============================================================

# for item in list:          loop over any iterable
# for i in range(n):         loop n times
# for i, v in enumerate():   loop with index
# for a, b in zip(l1, l2):   loop two lists together
# for k, v in dict.items():  loop over dictionary
# while condition:            loop while true
# break                       exit loop immediately
# continue                    skip to next iteration
# pass                        do nothing (placeholder)
# else (on loop)              runs if loop ended without break
# [x for x in list]          list comprehension
