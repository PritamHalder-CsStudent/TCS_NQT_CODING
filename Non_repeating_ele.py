def solve():
   n=int(input())
   arr=list(map(int,input().strip().split()))
   pos_map={}
   s=""
   for ele in arr:
       pos_map[ele]=pos_map.get(ele,0)+1

   for key in pos_map:
       if pos_map[key]==1:
          s=s+" "+str(key)

   if len(s)==0:
      print(-1)

   print(s.strip()) 



solve()
     