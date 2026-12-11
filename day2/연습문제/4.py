balances = {"민수": 3000, "지영": 1000, "수빈": 5000}
fares = (
    ("버스", 1500),
    ("지하철", 1400),
    ("마을버스", 1200)
)
rides = [
    ("민수", "버스"),
    ("지영", "지하철"),
    ("수빈", "마을버스"),
    ("민수", "지하철"),
    ("현우", "버스"),
    ("수빈", "택시")
]

# 쉽게 검색할 수 있게 튜플을 딕셔너리로
fares_dict = dict(fares)

# 건수
count = 0

# 차감 금액
total = 0

for name, transport in rides:

    if name not in balances:
        print(f"{name} / {transport}: 미등록 카드")
        continue

    if transport not in fares_dict:
        print(f"{name} / {transport}: 이용 불가")
        continue

    # 요금
    fare = fares_dict[transport]

    # 사람별 잔액이 요금보다 적은지 확인
    if balances[name] < fare:
        print(f"{name} / {transport}: 잔액 부족")
        continue

    balances[name] -= fare
    count += 1
    total += fare
    print(f"{name} / {transport}: 이용 완료 (잔액 {balances[name]}원)")

print()
print(f"성공한 이용: {count}건")
print(f"총 차감 금액: {total}원")

for name, balance in balances.items():
    # 사람별 최종 잔액을 출력
    print(f"{name}: {balance}원")