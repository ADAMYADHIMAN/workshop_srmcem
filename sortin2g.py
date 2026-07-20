

numbers = []

n = int(input("Enter how many numbers: "))

for i in range(n):
    value = int(input(f"Enter number {i + 1}: "))
    numbers.append(value)

for i in range(n):
    for j in range(0, n - i - 1):
        if numbers[j] > numbers[j + 1]:
            numbers[j], numbers[j + 1] = numbers[j + 1], numbers[j]

print("Sorted list in ascending order:")
print(numbers)
