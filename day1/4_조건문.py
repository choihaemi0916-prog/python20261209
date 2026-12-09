# score = int(input("점수 입력 : "))
# if score >= 60 :
#     print("합격")
#     print("축하~~")
# else:
#     print("불합격")

# number = int(input("숫자 입력 : "))

# if number % 2 == 0 :
#     print("짝수")
# else :
#     print("홀수")


# score = int(input("점수: "))
# if 0 <= score <= 100:
#     if score >= 90:
#         print("A")
#     elif score >= 80:
#         print("B")
#     elif score >= 70:
#         print("C")
#     elif score >= 60:
#         print("D")
#     else:
#         print("F")
# else:
#     print("잘못된 점수입니다.")        


# name = input("이름: ").strip()

# if name:
#     print(f"{name}님 환영합니다.")
# else:
#     print("이름을 입력해 주세요.")

# score = 100
# # 조건이 참이면 합격, 거짓이면 불합격을 저장합니다.
# result = "합격" if score >= 60 else "불합격"
# print(result)

is_admin = True
if is_admin:
    # 관리자 기능은 나중에 구현할 예정입니다.
    pass
else:
    print("일반 사용자")
print("프로그램 계속 실행")
