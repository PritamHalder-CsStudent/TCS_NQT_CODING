def solve():
   s=input().strip()
   n=len(s)
   star_cnt=s.count('*')
   hash_cnt=n-star_cnt
   if star_cnt>hash_cnt:
      return 1
   elif hash_cnt>star_cnt:
        return -1
   else:
       return 0


print(solve())
   