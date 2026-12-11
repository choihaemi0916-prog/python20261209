# 손님 이름(name)과 여러 개의 음식 가격(*prices)을 받는 계산기 기계를 만듭니다.
# *prices 앞의 별표(*)는 음식을 1개 시키든 10개 시키든 다 받아주는 마법의 장바구니예요!
def calculate_order(name, *prices):
    # 1. 장바구니(prices)에 음식이 몇 개 들어있는지 개수를 셉니다.
    count = len(prices)
    
    # 2. 장바구니에 있는 음식 가격을 모두 더해서 총 금액을 구합니다.
    total_price = sum(prices)
    
    # 3. 총 금액에 따라 얼마나 깎아줄지(할인율) 결정합니다.
    if total_price >= 50000:      # 5만 원 이상 샀으면?
        discount_rate = 0.10      # 10% (0.1) 할인!
    elif total_price >= 30000:    # 5만 원은 안 넘지만, 3만 원 이상 샀으면?
        discount_rate = 0.05      # 5% (0.05) 할인!
    else:                         # 3만 원보다 적게 샀으면?
        discount_rate = 0.0       # 할인은 없어요 (0원)
        
    # 4. 깎아줄 금액(할인 금액)을 계산합니다.
    # int()는 계산 결과 뒤에 붙는 지저분한 소수점(.0)을 깔끔하게 지워주는 역할을 해요.
    discount_amount = int(total_price * discount_rate)
    
    # 5. 원래 내야 할 총 금액에서 깎아줄 금액을 빼서 진짜 낼 돈을 구합니다.
    final_price = total_price - discount_amount
    
    # 6. 영수증처럼 화면에 예쁘게 글자를 보여줍니다.
    # 숫자 뒤에 붙은 :, 는 '20000'을 읽기 편하게 '20,000'처럼 쉼표를 찍어주는 마법이에요!
    print(f"손님 이름: {name}")
    print(f"주문 개수: {count}개")
    print(f"총 주문 금액: {total_price:,}원")
    print(f"할인 금액: {discount_amount:,}원")
    print(f"최종 결제 금액: {final_price:,}원\n") # 마지막 \n은 다음 손님과 헷갈리지 않게 한 줄 띄워주는 거예요.

# 이제 만든 계산기 기계를 실제로 사용해 봅시다!
print("===== 주문 내역 =====\n")
calculate_order("민수", 8000, 12000)                 # 민수는 음식 2개 주문
calculate_order("지영", 15000, 9000, 18000)          # 지영이는 음식 3개 주문
calculate_order("수빈", 7000)                        # 수빈이는 음식 1개 주문
calculate_order("현우", 12000, 15000, 8000, 20000)   # 현우는 음식 4개 주문