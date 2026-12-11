seats = [0, 0, 0, 0, 0, 0, 0, 0, 0, 0]

print("===== 영화관 좌석 예약 =====")

while True :
    print()
    print("좌석 번호 : ", end="")
    for i in range(len(seats)) :
        print(i+1, end =" ")
    
    print("\n좌석 상태 : ", end="")
    for seat in seats :
        if seat == 0 : 
            print("O", end= " ")
        else :
            print("X", end= " ")

    print()
    seat_num = int(input("예약할 좌석 번호(종료 : 0) : "))
    if seat_num == 0 :
        print("===== 프로그램 종료 =====")
        break

    if seat_num < 1 or seat_num > len(seats) :
        print("잘못된 좌석 번호입니다.")
        continue

    index = seat_num - 1
    if seats[index] == 1 :
        print("이미 예약된 좌석입니다.")
    else :
        seats[index] = 1
        print(f"{seat_num}번 자리가 예약되었습니다.")


print()
print(f"총 예약 좌석 : {seats.count(1)}")
print(f"남은 좌석 : {seats.count(0)}")



    