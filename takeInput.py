# take input
 
# 2 3  its a string that is space separeted 
'''
a,b=map(int,input().strip().split())
print("a:",a,end=" ")
print("b:",b,end=" ")
'''

# Input a 1d array : the array is given as string format "3,4,5,6,7"
'''
arr=list(map(int,input().strip().split(","))) 
print("array is :",arr)
print(type(arr[0]))
'''

# Input a 2d array: the array is given as space separeted
# "2,3,4 5,6,7, 8,9,0 " there every row separed by a single space 
'''
arr2d=[list(map(int, x.split(','))) for x in input().split()]
print("2d array is:",arr2d)
'''

# how to intialize empty 1d array
n=4 # num of elements contains in a array 
arr=[0]*n
print(arr)

# how to intialize empty 2d array
rows=4
cols=3
arr2d=[[0 for i in range(cols)] for j in range(rows)]
print(arr2d)


 