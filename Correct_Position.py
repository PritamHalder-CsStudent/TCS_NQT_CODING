def solve():
   n=int(input().strip())
   take=input().strip().split()
   arr=list(map(int,take))
   pos_map={}
  
   temp=sorted(arr)
   for i in range(len(temp)):
       pos_map[temp[i]]=i+1

   ans=[pos_map[ele] for ele in arr]
   
   print(ans)
   print(temp)


solve()

       
   
   