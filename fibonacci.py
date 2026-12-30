def fibonacci_iterative(n):
    a,b=0,1
    for i in range(n):
        print(a,end=" ")
        a,b=b,a+b
def fibonacci_recursive(n):
            if n<=1:
                return n
            return fibonacci_recursive(n-1)+fibonacci_recursive(n-2)
num=int(input("enter no of terms:"))
print("fibonacci series using iteration:",end=" ")
fibonacci_iterative(num)

print("\nfibonacci series using recursion:",end=" ")
for i in range(num):
    print(fibonacci_recursive(i),end=" ")
