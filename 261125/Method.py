"""
이름, 국어, 영어를 입력 받아서
이름    국어    영어를 출력하는 user_prt 함수를 만드시오
자료는 외부에서 입력받아 user_ptr 호출하도록
"""


def user_prt(name: str, ko: int, en: int):
    print(f"이름: {name}  국어: {ko}  영어: {en}")


user_prt(input("이름: "), input("국어: "), input("영어: "))

"""
함수 이름: user_total
매개변수 kor, eng
두 수를 합한 값의 결과를 내보내는 함수
"""


def user_total(kor: int, eng: int):
    return kor + eng
