# list = [1,2,3]
# print(len(list))

# def add(x : int, y : int) -> int:
#     """두 정수를 더한 결과를 반환합니다."""
#     return x+y

# print(add(3,5))


# 1. 장바구니에 담긴 물건의 총액을 계산하는 'subtotal' 상자(함수)를 만들어요.
def subtotal(cart):
    total = 0  # 처음 합계는 0원으로 시작해요.
    for item in cart:  # 장바구니(cart)에 있는 물건(item)을 하나씩 꺼내서 반복해요.
        # 물건 한 개 가격(price) × 개수(quantity)를 계산해서 total에 차곡차곡 더해요.
        total += item["price"] * item["quantity"]
    return total  # 다 더한 총액을 계산 결과로 돌려줘요.

# 2. 할인 금액을 계산하는 'discount' 상자(함수)를 만들어요.
# amount는 상품 합계이고, member=False는 기본값이 '회원이 아님'이라는 뜻이에요.
def discount(amount, member=False):
    # 회원은 상품 합계의 10%를 할인받습니다.
    # 만약 회원(member가 True)이면 합계를 10으로 나눈 몫(//)만큼 할인하고, 아니면 0원 할인해요.
    return amount // 10 if member else 0

# 3. 배송비를 계산하는 'shipping' 상자(함수)를 만들어요.
def shipping(amount):
    # 금액이 30,000원 이상이면 배송비가 0원(무료), 30,000원보다 적으면 3,000원이에요.
    return 0 if amount >= 30000 else 3000

# --- 여기서부터 실제로 계산을 시작해요! ---

# 장바구니 목록이에요: 12,000원짜리 2개와 10,000원짜리 1개가 들어 있어요.
cart = [{"price": 12000, "quantity": 2}, {"price": 10000, "quantity": 1}]

# subtotal 함수로 상품 합계를 구해요. (12000*2 + 10000*1 = 34,000원)
amount = subtotal(cart)

# 회원(member=True)이라고 가정하고 할인 금액을 구해요. (34,000원의 10% = 3,400원)
sale = discount(amount, member=True)

# 할인받은 금액(34,000 - 3,400 = 30,600원) 기준으로 배송비를 구해요.
# 30,600원은 30,000원 이상이므로 배송비는 0원이에요!
fee = shipping(amount - sale)

# :, 는 숫자가 클 때 세 자리마다 쉼표(,)를 찍어 예쁘게 보여주는 마법이에요.
print(f"상품 합계: {amount:,}원")          # 상품 합계: 34,000원
print(f"할인: {sale:,}원")                # 할인: 3,400원
print(f"배송비: {fee:,}원")              # 배송비: 0원
# 최종 결제 금액: 원래 합계(34,000) - 할인(3,400) + 배송비(0) = 30,600원
print(f"결제 금액: {amount - sale + fee:,}원")