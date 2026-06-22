# [실습 7] 입력 받기 (사용자와 소통하기)

# 1. 사용자에게 이름 입력받기
# 프로그램을 실행하면 질문이 나오고, 입력할 때까지 멈춰서 기다립니다!
name = input("당신의 이름은 무엇인가요? ")
print(name, "님, 만나서 반갑습니다!")

# 2. 숫자를 입력받아 계산하기 (int 변환 주의!)
# input()으로 받은 값은 문자이므로, 계산하려면 int()로 감싸서 숫자로 만들어야 합니다.
age_str = input("올해 몇 살이신가요? ")
age = int(age_str) # 문자를 숫자(정수)로 변환!

next_year_age = age + 1
print("내년에는", next_year_age, "살이 되시겠네요!")

# [도전 과제]
# 두 개의 숫자를 입력받아서 두 수의 합을 출력하는 계산기를 만들어보세요.
num1_str = input("첫 번째 숫자를 입력하세요: ")
num2_str = input("두 번째 숫자를 입력하세요: ")

num1 = int(num1_str)
num2 = int(num2_str)

result = num1 + num2
print(num1, "+", num2, "=", result)
