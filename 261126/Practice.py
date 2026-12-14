import datetime

"""
주민번호를 입력받아 생년월일, 성별, 나이를 출력하시오.

ex 101010-3010111

생년월일:

성별: 남/여

나이:
"""
id_num = input("주민번호 입력: ")
info = id_num.split("-")
year = int(info[0][:2])
month = int(info[0][2:4])
day = int(info[0][4:6])

gender = info[1][0]
if gender == "1" or gender == "2":
    year += 1900
    match gender:
        case "1":
            gender = "남"
        case "2":
            gender = "여"
else:
    year += 2000
    match gender:
        case "3":
            gender = "남"
        case "4":
            gender = "여"

today = datetime.date.today()
birth = datetime.datetime(year, month, day)
age = today.year - birth.year
if (today.month, today.day) < (birth.month, birth.day):
    age -= 1

print(f"생년월일: {info[0]}")
print(f"성별: {gender}")
print(f"나이: {age}")
