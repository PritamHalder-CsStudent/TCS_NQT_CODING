
def digit_sum(N):
    d_sum=0
    while N!=0:
        rem=N%10
        d_sum+=rem
        N=N//10
    return d_sum

        

def solve():
    N=int(input())
    R=int(input())
    if R==0:
        print(0)
    s1=digit_sum(N)*R
    ans=digit_sum(s1)
    print(ans)
    
solve()   
        
        