
def solve():
    n=int(input())
    take=input()       # taking input space separed format  
    nums=list(map(int,take.strip().split()))  # strip() is used to remove leading and trailing spaces if any 
    # and then split() is used to split the string into a list of strings based on spaces. 
    # Finally, map(int, ...) converts each string in the list to an integer, resulting in a list of integers.
    
    
    indx=0
    cntOne=0
    cntTwo=0
    for ele in nums:
        if ele==0:
            nums[indx]=ele
            indx+=1
        elif ele==1:
            cntOne+=1
        else:
            cntTwo+=1
    
    for i in range(cntOne):
        nums[indx]=1
        indx+=1
    for j in range(cntTwo):
        nums[indx]=2
        indx+=1  
    
    for ele in nums:
        print(ele,end=" ")  
        

solve()
             
                    