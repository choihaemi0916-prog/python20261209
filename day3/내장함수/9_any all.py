scores = [55, 80, 95]
# 각 점수가 60점 이상인지 검사합니다.
checks = [score >= 60 for score in scores]
print(checks)
print(any(checks))
print(all(checks))
# 빈 데이터의 결과도 기억해 두세요.
print(any([]))
print(all([]))