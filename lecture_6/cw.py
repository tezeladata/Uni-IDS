# First task
def even_or_odd(x): return f"{x} is even" if x%2==0 else f"{x} is odd"
# print(even_or_odd(int(input("Enter natural number: "))))

# Extra task
def is_prime(x):
    if x<=0: return "Invalid input!!!"
    elif x==1: return "1 is not prime!!!"

    for i in range(2, int(x**0.5)+1):
        if x%i==0: return f"{x} is not prime!!!"
    return f"{x} is prime !!!"
# print(is_prime(int(input("Enter natural number: "))))