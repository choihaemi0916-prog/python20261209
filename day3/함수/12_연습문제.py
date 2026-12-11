# 1. 도서관에 있는 책과 남은 권수를 정리한 표(딕셔너리)예요.
# "책 제목": 남은 권수 형태로 들어 있어요.
books = {
    "파이썬": 3,      # 파이썬 책은 3권 있어요.
    "자바": 2,        # 자바 책은 2권 있어요.
    "데이터베이스": 1, # 데이터베이스 책은 1권 있어요.
    "HTML": 0         # HTML 책은 0권(다 빌려 가서 없음)이에요.
}

# 2. 친구들이 책을 빌리겠다고 신청한 순서대로 적은 명단(리스트)이에요.
# (친구 이름, 빌릴 책 제목, 빌릴 권수)가 한 묶음씩 들어 있어요.
requests = [
    ("민수", "파이썬", 2),
    ("지영", "자바", 1),
    ("수빈", "파이썬", 2),
    ("현우", "HTML", 1),
    ("지민", "데이터베이스", 1),
    ("유진", "리액트", 1),
    ("서준", "자바", 1)
]


# [함수 1] 책을 빌릴 수 있는지 검사하는 도우미 함수예요.
# book_list: 전체 책 목록, book_name: 빌릴 책 이름, qty: 빌리려는 권수
def check_available(book_list, book_name, qty):
    # 첫 번째 검사: 도서관 책 목록에 아예 없는 책인가요?
    if book_name not in book_list:
        return False, "존재하지 않는 도서"  # 빌릴 수 없음(False)과 이유를 돌려줘요.

    # 현재 도서관에 남은 책 권수를 꺼내 와요.
    remain = book_list[book_name]

    # 두 번째 검사: 남은 책이 0권인가요?
    if remain == 0:
        return False, "남은 도서 없음"

    # 세 번째 검사: 빌리려는 권수가 남은 책보다 더 많나요?
    if qty > remain:
        return False, "수량 부족"

    # 위 세 가지 문제에 해당하지 않으면 책을 빌릴 수 있어요!
    return True, "대출 성공"


# [함수 2] 책을 빌려 줄 때 남은 책 권수를 줄이는 함수예요.
# qty=1 처럼 '='을 쓰면, 권수를 안 적었을 때 기본으로 1권으로 생각해요.
def borrow_book(book_list, book_name, qty=1):
    # 원래 있던 권수에서 빌려 간 권수(qty)만큼 빼서 다시 저장해요.
    book_list[book_name] = book_list[book_name] - qty


# [함수 3] 신청 명단을 처음부터 끝까지 처리하고 결과를 화면에 보여 주는 함수예요.
def process_borrow_requests(book_list, borrow_requests):
    total_requests = len(borrow_requests)  # 전체 신청 횟수 (명단에 있는 줄 수)
    success_count = 0                     # 대출 성공한 횟수(처음엔 0번)
    fail_count = 0                        # 대출 실패한 횟수(처음엔 0번)
    total_borrowed_qty = 0                # 성공해서 빌려 간 책의 총 권수(처음엔 0권)

    print("===== 도서 대출 처리 결과 =====")
    print()  # 보기 좋게 한 줄 띄워요.

    # 신청 명단에서 한 사람씩 차례대로 꺼내서 확인해요.
    for member, book_name, qty in borrow_requests:
        # check_available 함수에게 빌릴 수 있는지 물어보고, 결과(True/False)와 메시지를 받아요.
        can_borrow, message = check_available(book_list, book_name, qty)

        if can_borrow:  # 빌릴 수 있을 때(True)
            borrow_book(book_list, book_name, qty)  # 남은 책 권수를 줄여요.
            success_count += 1                      # 성공 횟수를 1 늘려요.
            total_borrowed_qty += qty               # 빌려 간 총 권수에 이번 권수를 더해요.
            print(f"{member} / {book_name} {qty}권: {message}")
        else:  # 빌릴 수 없을 때(False)
            fail_count += 1  # 실패 횟수를 1 늘려요.
            print(f"{member} / {book_name} {qty}권: 대출 실패 ({message})")

    print()
    print("===== 대출 결과 집계 =====")
    print()
    print(f"전체 대출 신청: {total_requests}건")
    print(f"대출 성공: {success_count}건")
    print(f"대출 실패: {fail_count}건")
    print(f"총 대출 도서: {total_borrowed_qty}권")

    print()
    print("===== 남은 도서 현황 =====")
    print()
    # 마지막에 책 목록을 하나씩 꺼내서 남은 권수를 보여 줘요.
    for book_name, remain in book_list.items():
        if remain == 0:
            # 남은 책이 0권이면 뒤에 "(대출 불가)"를 함께 적어요.
            print(f"{book_name}: {remain}권 (대출 불가)")
        else:
            print(f"{book_name}: {remain}권")


# 이 파일을 직접 실행했을 때만 아래 줄을 실행해서 프로그램을 시작해요.
if __name__ == "__main__":
    process_borrow_requests(books, requests)