def solve():
   take=input().strip()
   stack=[]
   par_map={'}':'{',']':'[',')':'('}
   open='[{('
   for ch in take:
       if ch in open:
          stack.append(ch)
       elif ch not in open:
            if not stack or par_map[ch]!=stack[-1]:
               return False
            stack.pop()
            
   if len(stack)==0:
      return True
   return False    

print(solve())            
   