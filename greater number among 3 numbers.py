#get all three number from user , to find the garter number among them
num1 = int(input("Enter first number: "))
num2 = int(input("Enter second number: "))                                                 
num3 = int(input("Enter third number: "))

if (num1 >= num2) and (num1 >= num3):
    greatest = num1 
        
    elif (num2 >= num1) and (num2 >= num3):
    greatest = num2    
     
else:
    greateest = num3
    
print("the greatest number is", greatest)

