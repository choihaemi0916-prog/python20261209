# 1. 검사할 이메일들이 들어있는 목록(바구니)입니다.
emails = [
    " USER01@gmail.com ",
    "user02@naver.com",
    "USER01@GMAIL.COM",
    "hello123",
    " user03@daum.net ",
    "user04@naver.com",
    "test@",
    "USER02@NAVER.COM",
    "admin@gmail.com"
]

# 처음 들어온 이메일이 총 몇 개인지 셉니다. (9개)
total_count = len(emails)

# 잘못된 이메일 개수를 세기 위해 0부터 시작하는 숫자판을 만듭니다.
invalid_count = 0

# 제대로 된(유효한) 이메일만 골라 담을 빈 바구니를 준비합니다.
valid_emails = []

# 목록(emails)에서 이메일을 하나씩 꺼내서 검사합니다.
for email in emails:
    # 앞뒤의 쓸데없는 띄어쓰기(공백)를 자르고, 대문자를 모두 소문자로 바꿉니다.
    cleaned = email.strip().lower()
    
    # '@' 기호가 딱 1개만 있는지 확인합니다. 1개가 아니면 잘못된 이메일입니다!
    if cleaned.count('@') != 1:
        invalid_count += 1  # 잘못된 이메일 숫자판에 1을 더합니다.
        continue            # 더 이상 검사하지 않고 다음 이메일로 넘어갑니다.
        
    # '@' 기호를 기준으로 앞부분(아이디)과 뒷부분(도메인)으로 반으로 가릅니다.
    local_part, domain_part = cleaned.split('@')
    
    # 앞부분이 비었거나, 뒷부분이 비었거나, 뒷부분에 점('.')이 없으면 잘못된 이메일입니다!
    if len(local_part) == 0 or len(domain_part) == 0 or '.' not in domain_part:
        invalid_count += 1  # 잘못된 이메일 숫자판에 1을 더합니다.
        continue            # 다음 이메일로 넘어갑니다.
        
    # 위의 까다로운 검사를 모두 통과했다면, 합격 바구니에 넣습니다.
    valid_emails.append(cleaned)

# set()으로 똑같은 이메일(중복)을 없애고, sorted()로 가나다(ABC) 순으로 예쁘게 줄을 세웁니다.
unique_emails = sorted(set(valid_emails))

# (중복 제거 전 합격 개수) - (중복 제거 후 최종 개수) = 버려진 중복 이메일 개수입니다.
duplicate_count = len(valid_emails) - len(unique_emails)

# 살아남은 진짜 유효한 이메일이 총 몇 개인지 셉니다.
final_count = len(unique_emails)

# 도메인(gmail.com 등)별로 몇 명씩 있는지 기록할 수첩(딕셔너리)을 만듭니다.
domain_counts = {}

# 최종 합격한 이메일들을 하나씩 꺼내면서 어떤 도메인을 쓰는지 셉니다.
for email in unique_emails:
    # '@' 기호를 기준으로 잘랐을 때 [1]번째, 즉 뒷부분(도메인)만 쏙 뽑아냅니다.
    domain = email.split('@')[1]
    
    # 수첩에 적힌 기존 인원수(없으면 0명)에 1명을 더해서 다시 수첩에 적습니다.
    domain_counts[domain] = domain_counts.get(domain, 0) + 1

# --- 여기서부터는 화면에 결과를 예쁘게 보여주는 부분입니다 ---

print("===== 유효한 이메일 목록 =====")
# enumerate(..., 1)을 써서 1번부터 번호표를 붙여가며 하나씩 출력합니다.
for i, email in enumerate(unique_emails, 1):
    print(f"{i}. {email}")

print("===== 이메일 검사 결과 =====")
# 앞에서 열심히 세어둔 숫자들을 화면에 보여줍니다.
print(f"전체 이메일: {total_count}개")
print(f"잘못된 이메일: {invalid_count}개")
print(f"제거된 중복 이메일: {duplicate_count}개")
print(f"최종 유효한 이메일: {final_count}개")

print("===== 도메인별 회원 수 =====")
# 수첩에 적힌 도메인 이름들을 알파벳 순으로 정렬해서 몇 명인지 보여줍니다.
for domain in sorted(domain_counts):
    print(f"{domain}: {domain_counts[domain]}명")
