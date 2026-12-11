text = "banana"
# na가 처음 등장하는 위치는 2입니다.
print(text.find("na"))
print(text.index("na"))
print(text.find("z"))
# a가 몇 번 나오는지 셉니다.
print(text.count("a"))
print(text.count("na"))

if text.find("z") == -1 :
    print("해당 문자 없음")

text = "사과,바나나,포도"
# 쉼표를 기준으로 문자열을 세 조각으로 나눕니다.
fruits = text.split(",")
print(fruits)
print(fruits[1])
# 공백이 여러 개 있어도 기본 split은 단어만 꺼냅니다.
print("  red   blue  ".split())
# 쉼표가 연속되면 빈 문자열도 결과에 들어갑니다.
print("a,,b".split(","))
# 최대 한 번만 나눕니다.
print("a:b:c".split(":", 1))