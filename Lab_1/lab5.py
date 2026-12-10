limit=int(input("Add numbers up to:"))
total=0
for num in range(1,limit+1):
    total+=num
print(f"Adding 1 through {limit} gives:",total)