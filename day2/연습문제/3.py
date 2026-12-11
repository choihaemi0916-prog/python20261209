required = {"텐트", "침낭", "랜턴", "물", "의자"}
packed = {"텐트", "랜턴", "물", "카메라"}

print(f"챙긴 필수 준비물: {required & packed}")
print(f"빠진 준비물: {required - packed}")
print(f"추가 준비물: {packed - required}")

item = input("새로 챙긴 물건: ")
packed.add(item)
print(f"빠진 준비물: {required - packed}")
print(f"남은 준비물 개수: {len(required - packed)}개")

if len(required - packed) == 0 :
    print("출발 준비 완료")
else :
    print("준비물이 부족합니다.")