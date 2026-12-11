def show_info(**kwargs):
    # 이름과 값을 딕셔너리로 받아 하나씩 출력합니다.
    print(kwargs, type(kwargs))
    for k, v in kwargs.items():
        print(f"{k} : {v}")

show_info(name="유나", age=20, city="인천")