def solve():
   str1=input().strip()
   str2=input().strip()
   s=""
   for ch in str1:
       if ch not in str2:
          s=s+ch
   print(s)


solve()
   
   