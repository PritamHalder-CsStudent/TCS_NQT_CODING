#2 3 
#4,5 6,7 4,3
arr=input().split()
print('Number of students and subjects',arr)
#write constraints if any mention like stu and sub >0 
stu=int(arr[0])
sub=int(arr[1])
print(sub)
marks=input().split()
print('Got marks as 1D array of str',marks)
nums=[]

for i in range(sub):
  nums.append(marks[i].split(','))
print('converted to 2D array of str',nums)
avg=[]

for i in range(sub):
  s=0
  for j in range(stu):
    x=int(nums[i][j])
    s+=x
    
  avg.append(s/stu)
    
print('got averages of each subject',avg)   
qualify= [[0 for j in range(stu)] for i in range(sub)]   

for i in range(sub):
  for j in range(stu):
    if int(nums[i][j])>avg[i] :
      qualify[i][j]=1
    else:
      qualify[i][j]=0
       

print('Students got 1 are qualified..0 are not',qualify)


#printing the result
result=[]
for i in range(stu):
  x=0
  for j in range(sub):
     x=x+qualify[j][i]
     
  result.append(x)
  
print('Required result',result)





