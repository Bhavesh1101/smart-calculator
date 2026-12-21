x = 7              # int (whole number)
price = 3.5        # float (decimal)
name = "calc"      # str (text)
ok = True          # bool
print(x, price, name, ok)
print(type(x))     # shows <class 'int'>

print(10 + 3)    # 13
print(10 / 3)    # 3.3333 (always a float)
print(10 // 3)   # 3 (floor division)
print(10 % 3)    # 1 (remainder, NOT percent!)
print(2 ** 3)    # 8 (power)

expr = "3 + 4"
print(len(expr))        # 5
print(expr[0])          # '3' (first character, index starts at 0)
print(expr[-1])         # '4' (last character)
print(expr.strip())     # removes spaces at the ends
print(expr.replace(" ", ""))   # '3+4'

ch = "-"
if ch == "+":
    print("plus")
elif ch == "-":
    print("minus")
else:
    print("something else")

for ch in "3+4":
    print(ch)

i = 0
while i < 10:
    print(i)
    i += 1  

stack = []
stack.append(5)    # push
stack.append(8)    # push
print(stack)       # [5, 8]
top = stack.pop()  # pop, returns 8
print(top, stack)  # 8 [5]
print(stack[-1])   # peek at the top without removing

def add(a, b):
    return a + b

print(add(2, 3))   # 5