# 쇼핑몰에서 받은 글자(문자열) 데이터입니다.
names = "키보드,마우스,모니터,스피커"
prices = "35000,15000,180000,25000"
quantities = "2,3,1,2"

# 1. 쉼표(,)를 기준으로 글자를 싹둑 잘라서 기차 칸(리스트)에 하나씩 담습니다.
# 결과: ['키보드', '마우스', '모니터', '스피커']
name_list = names.split(",")
price_str_list = prices.split(",")      # 아직은 글자 상태인 가격표 ('35000')
quantity_str_list = quantities.split(",") # 아직은 글자 상태인 수량 ('2')

# 2. 계산을 하려면 글자('35000')를 진짜 숫자(35000)로 바꿔야 합니다.
price_list = []     # 숫자 가격을 담을 빈 바구니
quantity_list = []  # 숫자 수량을 담을 빈 바구니

# 가격표 칸수(4번)만큼 반복하면서 글자를 숫자로 바꿔 바구니에 넣습니다.
for p in price_str_list:
    price_list.append(int(p))  # int()는 글자를 숫자로 변신시켜 줍니다!

# 수량도 똑같이 숫자로 바꿔서 바구니에 넣습니다.
for q in quantity_str_list:
    quantity_list.append(int(q))

# 상품별 주문 금액(가격 × 수량)을 차곡차곡 모아둘 빈 바구니를 만듭니다.
order_prices = []

print("===== 상품 주문 내역 =====\n")

# 3 & 4. 상품 개수(4개)만큼 0번 칸부터 3번 칸까지 순서대로 꺼내서 계산합니다.
# 컴퓨터는 숫자를 0부터 셉니다! (0:키보드, 1:마우스, 2:모니터, 3:스피커)
for i in range(len(name_list)):
    name = name_list[i]          # i번째 상품 이름 꺼내기
    price = price_list[i]        # i번째 상품 가격 꺼내기
    qty = quantity_list[i]       # i번째 상품 수량 꺼내기
    
    # 주문 금액 계산 (가격 곱하기 수량)
    total = price * qty
    
    # 계산한 주문 금액을 나중에 쓰기 위해 바구니에 넣어둡니다.
    order_prices.append(total)
    
    # 화면에 예쁘게 출력하기
    # i는 0부터 시작하니까, 사람 눈에 익숙하게 1을 더해서(i + 1) 번호를 매깁니다.
    print(f"{i + 1}. {name}")
    
    # 숫자 뒤에 :, 를 붙이면 35000 -> 35,000 처럼 쉼표를 자동으로 찍어줍니다!
    print(f"가격: {price:,}원")
    print(f"수량: {qty}개")
    print(f"주문 금액: {total:,}원\n")  # \n 은 한 줄 띄어쓰기(엔터)입니다.

# 5. 전체 합계 구하기
# sum()은 바구니 안에 있는 모든 숫자를 한 번에 다 더해주는 마법의 함수입니다.
all_qty = sum(quantity_list)      # 모든 수량 더하기 (2 + 3 + 1 + 2 = 8)
all_price = sum(order_prices)     # 모든 주문 금액 더하기

# 6. 가장 비싼 주문 금액과 그 상품 이름 찾기
# max()는 바구니에서 가장 큰 숫자를 찾아줍니다.
max_price = max(order_prices)

# 가장 비싼 금액(180000)이 바구니의 몇 번째 칸에 있는지 찾습니다. (2번 칸에 있음!)
max_index = order_prices.index(max_price)

# 상품 이름 바구니에서도 똑같이 2번 칸에 있는 이름('모니터')을 꺼냅니다.
max_name = name_list[max_index]

# 7. 최종 결과 출력하기
print("===== 주문 결과 =====")
print(f"전체 주문 수량: {all_qty}개")
print(f"총 주문 금액: {all_price:,}원")
print(f"최고 주문 금액 상품: {max_name}")
print(f"최고 주문 금액: {max_price:,}원")
