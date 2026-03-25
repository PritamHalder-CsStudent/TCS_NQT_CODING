

def is_prime(n):
    if n<=1:
        return False
    for i in range(2,int(n**0.5)+1):
        if n%i==0:
            return False
    return True        

            

def solve():
    n=input()
    arr=list(map(int,n.strip().split(",")))
    sum=0
    for ele in arr:
        if is_prime(ele):
            sum+=ele
            
    print(sum)
    
solve()            
    