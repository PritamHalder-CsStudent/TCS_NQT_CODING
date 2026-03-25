
def solve():
    n=int(input())
    take=input()  # take input comma separeted
    arr=list(map(int,take.split(","))) 
    
    cnt=0
    preMax=float('-inf')
    for ele in arr:
        if ele>preMax:
            preMax=max(ele,preMax)
            cnt+=1
    
    print(cnt)


solve()        