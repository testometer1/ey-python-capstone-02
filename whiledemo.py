

sum = 0
while True:
    i = int(input("Enter your Number"))
    if(i  < 0):
        continue
    sum = sum + i
    print("Your sum is ", sum)
    proceed = input("You want to proceed ? (Y/N)")
    if proceed == "N":
        break

print("Thanks for using my calculator")

# jump - break and continue
# skip that particular iteration

