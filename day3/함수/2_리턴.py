# 파이썬은 2개 이상의 값 리턴 가능

def calculator(x, y) :
    return x+y, x*y

result = calculator(3,5)
print(result)

a, b = calculator(2,3)
print(a, b)