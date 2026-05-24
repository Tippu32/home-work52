#write a program to multyply n to m with two methods.1iterations and n iterations
#method 1: using iterations
def multiply_iterations(n, m):
    result = 0
    for i in range(m):
        result += n
    return result
#method 2: using recursion
def multiply_recursion(n, m):
    if m == 0:
        return 0
    else:
        return n + multiply_recursion(n, m - 1)
#taking input from user
n = int(input("Enter the value of n: "))
m = int(input("Enter the value of m: "))
#calling the functions and displaying the results
result_iterations = multiply_iterations(n, m)
result_recursion = multiply_recursion(n, m)
print(f"Result using iterations: {result_iterations}")
print(f"Result using recursion: {result_recursion}")
