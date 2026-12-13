import random
def collatz_list(x):
    res = []
    while x != 1:
        res.append(x)
        if x%2==0: x//=2
        else: x=x*3+1
    return res + [1]
# print(collatz_list(random.randint(0, 1000)))