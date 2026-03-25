# you have given a integer number and convert decimal value to Binary representation . 
# Toggle all bits of it after the most significant bit including the most significant bit . 
# Print the possitive integer value 

# Example 1:
# input : 10 and this binary is 1010 . after toogle this is 0101 and this equal to 5 in decimal 
# and the ouput is : 5

def solve():
    n=int(input())
    binary_str=bin(n)[2:]   # bin function convert decimal to binary but it add '0b' at the starting of result ,so i slice it
    toogle_str=""               
    for bit in binary_str:
        if bit=='1':
            toogle_str+='0'
        else:
            toogle_str+='1'
    res=int(toogle_str,2)  # help to convert binary string value to decimal , for base 2 is need because string is given a number
    print(res)            
    
    
solve()
        
        
