def greet(name: str = "Guest") -> str:
    """이름을 정제하여 인사말을 반환합니다."""
    formatted_name = name.strip().capitalize()
    return f"Hello, {formatted_name}!"

user_input = input("이름 입력하세요")
# 사용 예시, 오류발생
print(greet(123)) # 출력