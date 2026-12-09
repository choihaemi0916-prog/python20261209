# 10과 3을 더한 결과를 total이라는 이름에 저장합니다.
total = 10 + 3
# 저장된 결과를 화면에 보여 줍니다.
print(total)

# 멤버십 in, not in 포함 여부
# 동일성 is, is not	같은 객체인지 확인

a = 10
b = 3
# 각각의 계산 결과를 출력합니다.
print(a + b)
print(a - b)
print(a * b)
print(a / b)
print(a // b)
print(a % b)
print(a ** b)

print("apple" < "banana")
print("10" < "2")  # 첫 글자 1과 2를 비교합니다.
print(int("10") < int("2"))

# Python에는 Java의 count++ 또는 ++count에 해당하는 증감 연산자가 없습니다. 
# count += 1을 사용합니다. ++count는 문법상 단항 +를 두 번 적용할 뿐 값을 증가시키지 않습니다.

score = 85
# 두 비교 조건을 and로 연결합니다.
print(score >= 0 and score <= 100)
# 파이썬의 연속 비교 문법입니다.
print(0 <= score <= 100)
print(0 <= 120 <= 100)

print("==========")

message = "Hello Python"
# 문자열 안에 해당 글자들이 연속해서 들어 있는지 확인합니다.
print("Python" in message)
print("python" in message)
print("Java" not in message)
# 여러 이름을 모아 둔 리스트입니다.
users = ["홍길동", "김철수", "이영희"]
print("김철수" in users)
print("박민수" not in users)

print("==========")

# 내용은 같지만 별도로 만든 두 리스트입니다.
a = [1, 2]
b = [1, 2]
z = [2, 1]
# c는 a가 가리키는 바로 그 리스트를 가리킵니다.
c = a
print(a == b)
print(a == z)
print(a is b)
print(a is c)