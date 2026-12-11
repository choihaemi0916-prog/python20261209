words = ["Python", "is", "fun"]
# 단어 세 개를 공백으로 연결합니다.
print(" ".join(words))
# 슬래시를 사이에 넣어 연결합니다.
print("/".join(["2026", "12", "04"]))
# 빈 문자열을 구분자로 사용하면 바로 붙습니다.
print("".join(["a", "b", "c"]))
# 정수는 먼저 문자열로 바꿉니다.
numbers = [10, 20, 30]
texts = [str(n) for n in numbers]
print(", ".join(texts))


filename = "photo.JPG"
# 확장자를 소문자로 통일한 뒤 확인합니다.
if filename.lower().endswith(".jpg"):
    print("JPG 이미지입니다.")
code = "VIP-100"
print(code.startswith("VIP-"))
# 여러 확장자 중 하나인지 튜플로 검사할 수 있습니다.
print(filename.lower().endswith((".jpg", ".png")))