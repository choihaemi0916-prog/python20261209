# 일주일 동안 걸은 걸음 수를 리스트에 저장합니다.
steps = [4500, 8200, 6100, 10500, 7500, 12000, 3800]

total = sum(steps)
avg = total / len(steps)
max_step = max(steps)
min_step = min(steps)

count = 0
for step in steps :
    if step >= 8000 :
        count += 1

print("===== 일주일 걸음 수 분석 =====")
print(f"총 걸음 수 : {total}보")
print(f"평균 걸음 수 : {avg:.1f}보")
print(f"최대 걸음 수 : {max_step}보")
print(f"최소 걸음 수 : {min_step}보")
print(f"목표 달성 일수 : {count}일")