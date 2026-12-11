stations = ("서울", "광명", "천안아산", "대전", "동대구", "부산")

print(f"출발역 : {stations[0]}")
print(f"도착역 : {stations[-1]}")

print(f"전체 역 : {len(stations)}")

print(f"중간 정차 역 : {stations[2:5]}")

name = input("역 이름 입력 : ")
if name in stations :
    index = stations.index(name)
    print(f"{name}은 {index+1}번째 역입니다.")
else :
    print("운행하지 않는 역입니다.");