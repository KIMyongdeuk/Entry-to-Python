# [실습 5] 리스트 (여러 개의 데이터 다루기)

# 1. 리스트 만들기
inventory = ["검", "방패", "포션"]
print("현재 인벤토리:", inventory)

# 2. 리스트에 항목 추가하기 (append)
# 보물상자에서 '마법지팡이'를 얻었습니다!
inventory.append("마법지팡이")
print("아이템 획득 후:", inventory)

# 3. 리스트 항목 가져오기 (인덱싱)
# 파이썬은 0부터 셉니다. 첫 번째 아이템을 가져와 볼까요?
first_item = inventory[0]
print("가장 처음 얻은 아이템은?", first_item)

# 4. 리스트 항목 삭제하기 (pop)
# 포션(3번째 아이템, 인덱스 2)을 사용했습니다!
used_item = inventory.pop(2)
print(used_item, "을(를) 사용했습니다!")
print("남은 인벤토리:", inventory)


# [도전 과제]
# 여러분만의 '할 일 목록(todo_list)' 리스트를 만들고, 
# 오늘 할 일을 3가지 정도 append로 추가한 뒤 출력해보세요!
todo_list = []
todo_list.append("파이썬 공부하기")
todo_list.append("게임하기")
todo_list.append("일찍 자기")
print("오늘의 할 일:", todo_list)
