cart = []
while True:
    menu = input("1.추가 2.삭제 3.조회 0.종료: ")
    if menu == "1":
        # 입력받은 상품을 장바구니 끝에 넣습니다.
        name = input("상품명: ")
        if name in cart : 
            print("이미 등록된 제품")
        else :
            cart.append(name)
    elif menu == "2":
        name = input("삭제할 상품: ")
        # 존재하는 상품만 삭제하여 오류를 막습니다.
        if name in cart:
            cart.remove(name)
        else:
            print("없는 상품입니다.")
    elif menu == "3":
        print(cart)
    elif menu == "0":
        break
    else:
        print("잘못된 메뉴입니다.")
print("최종 장바구니:", cart)