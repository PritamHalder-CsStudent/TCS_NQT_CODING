
def solve():
   r=int(input())
   c=int(input())
   mat=[list(map(int,x.split(','))) for x in input().split()]
   
   ans_row=-1
   max_cnt=-1
   for i in range(r):
       cnt_one=mat[i].count(1)
       if cnt_one >max_cnt:
          max_cnt=cnt_one
          ans_row=i
   print(ans_row)
         

solve()


   