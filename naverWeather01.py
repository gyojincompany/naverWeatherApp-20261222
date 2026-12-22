# 국내 도시 전용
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

# 어제와의 온도 비교
yesterdayTemperText = weatherSoup.find("p",{"class":"summary"}).text.strip()
# print(yesterdayTemperText)

#날씨 문자(맑음, 흐림, 비...)
weatherText =weatherSoup.find("span",{"class":"weather before_slash"}).text.strip()
print("오늘 날씨: ", weatherText)

yesterdayTemperText = yesterdayTemperText.replace(weatherText, "").strip()
# ex) "어제보다 1° 높아요  맑음" 에서 weatherText값인 "맑음"만 공백으로 변환한 후 strip() 적용
# -> 맑음 만 제거
print("어제와의 온도 비교: ", yesterdayTemperText)

#체감 온도
senseTemperText = weatherSoup.find("dd",{"class":"desc"}).text.strip()
print("체감 온도: ", senseTemperText)

# 오늘 날씨 정보(미세먼지, 초미세먼지, 자외선...)
todayWeatherList = weatherSoup.select("ul.today_chart_list > li")
# print(todayWeatherList)

# 미세먼지 정보
dustInfo1 = todayWeatherList[0].find("span",{"class":"txt"}).text.strip()
print("미세먼지: ", dustInfo1)
# 초미세먼지 정보
dustInfo2 = todayWeatherList[1].find("span",{"class":"txt"}).text.strip()
print("초미세먼지: ", dustInfo2)







