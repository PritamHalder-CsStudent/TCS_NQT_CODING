
s=input()
arr=s.strip().split(" ")
len_matrix=arr[0].split(",")
row=int(len_matrix[0])
col=int(len_matrix[1])
print(f"row={row} col={col}")
original_arr=arr[1].replace("[","").replace("]","").split(",")
arr_2d=[]
for i in range(row):
    start=i*col
    end=start+col
    row_arr=[int(ele) for ele in original_arr[start:end]]
    arr_2d.append(row_arr)
    
print(original_arr)
print(arr_2d)
print(type(arr_2d), end=" ")
