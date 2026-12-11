#위치, 키워드 인자

def profile(name, age):
    print(f"{name}: {age}세")

profile("민수", 20)
profile(age=21, name="유나")
profile("지수", age=22)
# profile(age=22, "지수") 순서 바뀌면 안됨

def greet(name, message="안녕하세요"):
    print(f"{name}님, {message}!")

greet("홍길동")
greet("김철수", "ㅋㅋㅋㅋ")