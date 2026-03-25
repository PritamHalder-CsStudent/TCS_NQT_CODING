def solve():
   n=int(input())   
   arr=list(map(int,input().strip().split(",")))
   d=int(input())
   x=int(input())
   is_evenDate=d%2 == 0
   ans=0
   
   for ele in arr:
       if is_evenDate:
          if ele%2!=0:
             ans=ans+x
       else:
           if ele%2 == 0:
              ans+=x

   print(ans)
   print(is_evenDate)


solve()             