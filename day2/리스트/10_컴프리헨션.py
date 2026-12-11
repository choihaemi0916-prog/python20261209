# 일반 반복문으로 제곱 리스트를 만듭니다.
squares = []
for n in range(1, 6):
    squares.append(n ** 2)
print(squares)

print([n ** 2 for n in range(1, 6)])
print([n for n in range(1, 11) if n % 2 == 0])