amount = int(input("How much money would you like to withdraw?"))

bill1 = amount // 100
bill2 = (amount % 100)// 50
bill3 = ((amount % 100)% 50)// 20

print(" The first bill is", bill1)
print("The second bill is", bill2)
print("The third bill is", bill3)