def total(*args) :
    print(args)
    return sum(args)

result = total(3,5,3,5,6,2,6,3)
print(result)


def introduce(name, *hobbies):
    print(name)
    for hobby in hobbies:
        print(hobby)

introduce("민수", "축구", "독서")