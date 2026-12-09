# range(3)은 0, 1, 2를 차례대로 제공합니다.
# i에 숫자가 하나씩 들어올 때마다 아래 문장을 실행합니다.
for i in range(3):
    print("안녕하세요", i)
print("종료")


# # 문자열에서 문자를 하나씩 꺼냅니다.
# for ch in "Python":
#     print(ch, end=" ")

# for dan in range(2, 10):
#   for num in range(1, 10):
#     print(f"{dan} x {num} = {dan * num}")
#   print()


# # 반복을 시작하기 전에 숫자를 준비합니다.
# i = 1
# # i가 3 이하인 동안 반복합니다.
# while i <= 3:
#     print(i)
#     i += 1


# 종료 명령을 받을 때까지 반복합니다.
# while True:
#     command = input("명령: ")
#     if command == "종료":
#         break
#     print("입력한 명령:", command)
# print("프로그램 종료")

# 1부터 5까지 반복하되 3만 제외합니다.
for i in range(1, 6):
    if i == 3:
        continue
    print(i)