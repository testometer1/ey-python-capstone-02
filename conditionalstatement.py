
# conditional statement
# if else
# age <= 18 = child, >18 adult
# range = 0 - 18 = child, 19 - 30 - adult, 31 - 45 = mature, > 45 - old
age = 25
ageGroup = ""

if age <= 18:
    ageGroup = "Child"
elif age > 18 and age <= 30:
    ageGroup = "Adult"
elif age > 30 and age <= 45:
    ageGroup ="mature"
else:
    ageGroup = "Old"

print(f"{age} - {ageGroup}")


