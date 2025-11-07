# Collection Sorter
numbers = [3, 15, 8, 22, 11, 7, 18]
count = 0

for num in numbers:
    if num <= 10:
        continue
    print(num)
    count += 1

print(f"Total numbers greater than 10: {count}")
