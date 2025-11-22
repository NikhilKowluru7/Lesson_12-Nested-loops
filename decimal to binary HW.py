num = int(input("Enter a number: "))

bits = []

while num > 0:
    for _ in range(1):      # nested loop (runs once)
        bits.append(str(num % 2))
    num //= 2

binary = ""
for x in bits[::-1]:
    binary += x

print(binary)
