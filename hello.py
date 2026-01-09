def greet(name: str = "Guest") -> str:
    """이름을 정제하여 인사말을 반환합니다."""
    formatted_name = name.strip().capitalize()
    return f"Hello, {formatted_name}!"

# 사용 예시
print(greet("  alice  ")) # 출력: Hello, Alice!
