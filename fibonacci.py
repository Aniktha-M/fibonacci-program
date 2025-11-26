n = int(input("Enter the value of n: "))

fibonacci = []
a, b = 0, 1

for i in range(n):
    fibonacci.append(a)
    a, b = b, a + b

# Calculate sum
total_sum = sum(fibonacci)

# Display results
print("Fibonacci Series:", fibonacci)
print("Sum of first", n, "Fibonacci numbers:", total_sum)