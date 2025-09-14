def powerof8(num):
    if num<8:
        return False
    
    while num%2==0:
        num/=8
    return(num==1)




num=int(input("enter the number"))

print(f"{num} is a power of {powerof8(num)}")