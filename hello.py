def greet(name: str) -> str:
    """
    사용자의 이름을 받아 인사말을 출력하고 이름을 반환합니다.
    """
    formatted_name= name.strip().capitalize()

    return f"Hello, {formatted_name}!"
    
print(greet("  kj  "))
