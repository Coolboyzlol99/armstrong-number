#Starting print
print("In this program I have checked if a number is an armstrong number or not.")

#Taking input from user
num = int(input("Enter a number: "))

sum = 0

temp = num
while temp > 0:
    digit = temp % 10
    sum += digit ** 3
    temp = temp // 10

if num == sum:
    print(num ,"is an armstrong number.")
else:
    print(num ,"is not an armstrong number.")