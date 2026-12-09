age = 20
name = "홍길동"
print(age)
#print(name + 10)

print(age + 5)

user_name = "김철수"
user_age = 30
print(user_name, user_age)

print(type(user_name))
print(type(20).__name__)

print(type(True))
print(type(None))

#파이썬은 null이 없음 -> none

print("I'm a student")

message = """
안녕하세요 
파이썬
재밌다?
ㅋㅋㅋ
"""
print(message)

print("*" * 20)

print(len(message))

print("Python"[0])
print("Python"[-1])

print(message[4])


name = "홍길동"
age = 20

print(f"제 이름은 {name}이고 나이는 {age}살입니다.")
print(f"내년에는 {age + 1}살입니다.")

is_login = True
is_admin = False
print(is_login, is_admin)
# 비교 결과도 bool입니다.
print(20 > 18)
print(10 == 20)
print(type(is_login))

# 아직 전화번호를 입력하지 않았습니다.
phone = None
print(phone)
print(type(phone))
# None인지 확인할 때는 is None을 사용합니다.
print(phone is None)
phone = "010-1234-5678"
print(phone is None)

print("가격: " + str(5000))

# input()은 숫자를 입력해도 문자열을 반환합니다.
age_text = input("나이를 입력하세요: ")
age = int(age_text)
print(f"내년 나이: {age + 1}")