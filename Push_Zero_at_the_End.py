
def pushBack_zero(arr):
    n=len(arr)
    indx=0
    for i in range(n):
        if arr[i]!=0:
            arr[indx]=arr[i]
            indx+=1
    
    while indx<n:
        arr[indx]=0
        indx+=1
    return arr    

#  *** Take input array  such that elements are spereted by new line ****
# *** for Competitive Programming no need promt text , Comment no needed only do code 
n=int(input()) 
arr=[]
for i in range(n):
    ele=int(input())
    arr.append(ele)
    
print(pushBack_zero(arr))
    
    

                