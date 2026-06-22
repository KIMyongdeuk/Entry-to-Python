# [실습 8] 모듈 (무작위 수 구하기)

# 랜덤 기능을 사용하기 위해 random 모듈을 가져옵니다. (항상 맨 위에 씁니다!)
import random

# 1. 무작위 수(난수) 뽑기 (엔트리의 '1부터 10 사이의 무작위 수')
dice_number = random.randint(1, 6)
print("주사위를 굴렸습니다! 나온 숫자:", dice_number)

# 2. 리스트에서 무작위로 하나 뽑기 (random.choice)
# 오늘 점심 메뉴를 무작위로 골라봅시다.
lunch_menu = ["짜장면", "김밥", "돈까스", "햄버거", "떡볶이"]
today_pick = random.choice(lunch_menu)

print("오늘의 추천 점심 메뉴는?", today_pick)


# [도전 과제]
# 1부터 100 사이의 무작위 숫자를 하나 뽑아서 'secret_number'에 저장하고, 출력해보세요!
secret_number = random.randint(1, 100)
print("비밀 숫자가 생성되었습니다! (정답:", secret_number, ")")
