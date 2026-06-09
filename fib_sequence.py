"""
1. Create input for range of fibonacci sequence required.
2. State variables for the first two digits of the fibonacci sequence (being 0 and 1).
3. Use for loop to condition addition of last two numbers 
of the recurring sequence until it meets the range input.
"""

fib = int(input("Enter a number of choice: "))

a, b = 0, 1

while True:
    if fib <= 0:
        print("Please enter a number above 0")
        fib = int(input("Enter another number: "))
        break
    else:
        print("Fibonacci sequence:")
        break
    
for i in range(fib):
    print(a, end=" ")
    a, b = b, a + b