x = float(input("what's x?"))
y = float(input("what's y?"))
#here used float in place of integers so that we can also add decimal numbers
#if i want the ans to be round off integer not decimal

z = round(x/y, 2)

print(z)
print(f"{z:.2f}")
#z = round(x + y) 
# or add this z = int(x) + int(y)

#print(f"{z:,}")
# here f and :, help with commas
#print(int(input("what's x?")) + int(input("what's y?")))
#this can also be used in place of above codes but its too much