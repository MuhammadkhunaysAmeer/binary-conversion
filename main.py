decimal = float(input("enter a decimal no so i can convert it into binary: "))
binary = "" 
while decimal > 0:
    binary = str(decimal % 2)+ binary
    decimal = decimal // 2
print("binary is ", binary)     
    
