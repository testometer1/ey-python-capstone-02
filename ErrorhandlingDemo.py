
try:
    a = 10/2
    print("Result is ",a)
except ZeroDivisionError | ValueError:
    print("There is osme issue in code")
finally:
    print("i will always execute")

print("Now run my this logic")
