# 해외 지역 날씨 전용

import requests
from bs4 import BeautifulSoup

# 날찌 조회를 원하는 지역 입력 받기
weatherArea = input("날씨 조회를 원하시는 지역을 입력하세요:")
url = f"https://search.naver.com/search.naver?query={weatherArea}+날씨"
response = requests.get(url)
# print(response)

weatherSoup = BeautifulSoup(response.text, "html.parser")

# 날씨 조회 지역
areaText = weatherSoup.find("h2",{"class":"title"}).text.strip()
print("날씨조회지역: ", areaText)

# 현재 온도
nowTemperText = weatherSoup.select("div.temperature_text>strong")
# print(nowTemperText[0].text.strip())
nowTemperText = nowTemperText[0].text.strip()
nowTemperText = nowTemperText[5:] # 현재 온도 문자열을 제외한 온도값만 추출 슬라이싱
print("현재 온도: ",nowTemperText)

# 오늘 날씨(ex: 흐림, 맑음... )
weatherText = weatherSoup.find("p",{"class":"summary"}).text.strip()
senseTemperTextTemp = weatherSoup.select("p.summary > span.text")
senseTemperTextTemp = senseTemperTextTemp[0].text.strip()
# print(senseTemperTextTemp)
weatherText = weatherText.replace(senseTemperTextTemp, "").strip()
print("오늘 날씨: ", weatherText)


# 체감 온도
senseTemperText = weatherSoup.select("p.summary > span.text > em")
# print(senseTemperText[0].text.strip())
senseTemperText = senseTemperText[0].text.strip()
print("체감 온도: ",senseTemperText)
