# Implicit Type Casting
x = 10 # int
y = 2.5 # float

sum = x + y # 10.0 + 2.5 = 12.5
print(sum)
print("Type of Sum is:",type(sum))

# Explicit Type Casting
value = "100"
number = int(value)
print("Type of value is:",type(number))

f=float(value)
print("Type of f is:",type(f))

price = float(value)
price_str = str(price)
print("Price is:",price)
print("Type of price_str is:",type(price_str))
