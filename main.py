n = int(input("Enter a number: "))

for i in range(n):
    for j in range(n):
        print(i, j)

print("Outer loop runs n times.")
print("Inner loop runs n times for each outer loop.")
print("So, total runs = n * n")
print("Time complexity is O(n^2).")
print("Here n is:",n)