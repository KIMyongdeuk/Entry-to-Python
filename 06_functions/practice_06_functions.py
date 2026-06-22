# [실습 6] 함수 (나만의 블록 만들기)

# 1. 간단한 함수 만들기
# '인사하기' 블록을 직접 만들어 봅시다.
def say_hello():
    print("안녕하세요! 파이썬의 세계에 오신 것을 환영합니다.")
    print("오늘도 즐거운 코딩 하세요!")

# 만든 함수를 실행(호출)해 봅시다.
say_hello()
print("--- 다른 작업 중 ---")
say_hello() # 필요할 때마다 몇 번이든 다시 사용할 수 있습니다!


# 2. 값을 받는 함수 만들기 (매개변수)
# 이름을 전달하면 그 이름에 맞춰 인사하는 함수입니다.
def greet(name):
    print(name + "님, 반갑습니다!")

greet("엔트리봇")
greet("파이썬장인")


# [도전 과제]
# 두 개의 숫자를 받아서, 두 수를 더한 결과를 출력해주는 
# add_numbers(a, b) 함수를 만들고 실행해보세요!
def add_numbers(a, b):
    result = a + b
    print(a, "+", b, "=", result)

add_numbers(10, 5)
add_numbers(300, 200)
