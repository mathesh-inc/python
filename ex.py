filename = input().strip()

count = 0
with open(filename, "r") as file:
    for line in file:
        if line.strip():
            count += 1

print(count)