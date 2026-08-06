

# ls = [10,20,30]
# k = len(ls) # 3
#
# range(1,3) #0,1,2,3
# #for i in range(k):
rows = int(input("Enter rows: "))

for i in range(1,rows):
    for j in range(1,i):
        print("* ", end="")
    print()
for i in range(1,rows):
    for j in range(i,rows):
        print("* ", end="")
    print()



