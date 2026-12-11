lockers = {101: "민수", 102: "", 103: "지영", 104: ""}

while True :
    num = int(input("사물함 번호(종료: 0):"))
    if num == 0 :
        break

    if num not in lockers :
        print("존재하지 않는 사물함입니다.")
        continue

    if lockers[num] == "" :
        lockers[num] = input("이용자 이름:")
        print(f"{num}번 사물함 배정 완료")

    else :
        print(f"현재 이용자 : {lockers[num]}")
        answer = input("반납하시겠습니까? (y/n): ")

        if answer == 'y' : 
            lockers[num] = ""
            print(f"{num}번 사물함 반납 완료")

print(lockers);
count = 0
for num in lockers :
    if lockers[num] == "" :
        print(f"{num}번 : 비어 있음")
        count += 1
    else :
        print(f"{num}번 : {lockers[num]}")

print(f"빈 사물함 : {count}개")
            