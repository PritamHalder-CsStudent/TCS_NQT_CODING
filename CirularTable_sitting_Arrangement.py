
def fact(n):
    if n==0:
        return 1
    return n*fact(n-1)



def solve():
    take=int(input())
    res=2*fact(take-1)
    print(res)
    
solve()    
    