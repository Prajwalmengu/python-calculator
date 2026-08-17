import operator
num1 = int(input("Enter you first number"))
operator = input("select sign")
num2 = int(input("Enter your second number"))
 
 
if operator == "+":
        answer = num1 + num2
 
elif operator == "-":
        answer = num1 - num2
 
elif operator == "/":
        answer = num1 / num2
 
elif operator == "//":
        answer = num1 // num2
 
elif operator == "*":
        answer = num1 * num2
 
elif operator == "**":
        answer = num1 ** num2
 
elif operator == "%":
        answer = num1 % num2
 
else:
        answer ="invalid operator"
 
 
print(f"Result:{answer}")
 
