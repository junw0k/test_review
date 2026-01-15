from datetime import datetime

def greet_advanced(name: str = "Guest", lang: str = "en") -> str:
    """
    시간대별 맞춤 인사와 다국어 처리를 지원합니다.
    """
    name = name.strip().capitalize() or "Guest"
    hour = datetime.now().hour
    
    # 시간대별 인사말 결정
    if 5 <= hour < 12:
        greeting_map = {"en": "Good morning", "ko": "좋은 아침입니다"}
    elif 12 <= hour < 18:
        greeting_map = {"en": "Good afternoon", "ko": "즐거운 오후입니다"}
    else:
        greeting_map = {"en": "Good evening", "ko": "편안한 저녁입니다"}
        
    msg = greeting_map.get(lang, greeting_map["en"])
    
    return f"{msg}, {name}!"

# 테스트 (현재 시간에 따라 변함)
print(greet_advanced("alice", "ko")) # 출력: 즐거운 오후입니다, Alice! (오후 기준)
