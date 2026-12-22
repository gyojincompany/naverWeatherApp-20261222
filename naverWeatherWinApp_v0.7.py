# ver 0.5 네이버 날씨 크롤링 후 ui에 출력 완성
# ver 0.5 날씨 지역을 빈칸으로 입력 시 경고창 출력
# ver 0.5 날씨 지역 입력 후 엔터키 이벤트 처리 추가
# ver 0.5 날씨 입력에디터란에 focus 기능 추가

# ver 0.6 날씨 이미지 추가
# ver 0.7 30분 마다 날씨 데이터를 다시 불러오도록 하는 기능 추가


import sys

import PyQt5
from PyQt5.QtCore import QTimer
# 크롤링에 필요한 라이브러리
from bs4 import BeautifulSoup
import requests

# 윈도우 ui에 필요한 라이브러리
from PyQt5 import uic
from PyQt5.QtWidgets import *
from PyQt5.QtGui import QIcon, QPixmap

form_class = uic.loadUiType("ui/weather_app.ui")[0]

class WeatherApp(QMainWindow, form_class):
    def __init__(self):
        super().__init__()
        self.setupUi(self)
        self.setWindowTitle("오늘의 날씨")
        self.setWindowIcon(QIcon("img/weather_icon.png"))
        self.statusBar().showMessage("Weather Window Application VER 1.0.0")
        self.search_btn.clicked.connect(self.weather_crawling) # 버튼 클릭 이벤트 처리
        #엔터키 이벤트 처리
        self.area_input.returnPressed.connect(self.weather_crawling)

        # 30분 마다 자동으로 날씨 다시 조회하기
        self.timer = QTimer(self)

        # 타이머가 실행될 때마다 날씨 조회 메서드 호출
        self.timer.timeout.connect(self.weather_crawling)

        self.timer.start(60*1000*30) # 30분 설정-밀리세컨드




    # 날씨 이미지 출력 메서드
    def weather_image(self, weatherText):
        if "맑음" in weatherText:
            weatherImage = QPixmap("img/sun.png")
        elif "구름" in weatherText:
            weatherImage = QPixmap("img/cloud.png")
        elif "흐" in weatherText:
            weatherImage = QPixmap("img/cloud.png")
        elif "비" in weatherText or "소나기" in weatherText:
            weatherImage = QPixmap("img/rain.png")
        elif "눈" in weatherText:
            weatherImage = QPixmap("img/snow.png")
        else:
            self.weather_output.setText(weatherText)
            # 준비한 날씨 이미지가 없는 경우는 날씨 텍스트로 출력
            weatherImage = 0

        if weatherImage != 0 :
            self.weather_output.setPixmap(weatherImage)
        # weather_output 레이블 자리에 해당 이미지가 출력


    def weather_crawling(self): # 네이버에서 날씨를 크롤링해오는 메서드
        weatherArea = self.area_input.text() # 사용자가 입력한 지역명 텍스트 가져오기

        if weatherArea == "":
            QMessageBox.warning(self, "경고!", "조회할 날씨 지역은 필수 입력사항입니다.")
            self.area_input.setFocus()  # 입력창으로 커서가 이동
            return

        url = f"https://search.naver.com/search.naver?query={weatherArea}+날씨"

        response = requests.get(url)
        weatherSoup = BeautifulSoup(response.text, "html.parser")

        try:
            # 날씨 조회 지역
            areaText = weatherSoup.find("h2", {"class": "title"}).text.strip()
            print("날씨조회지역: ", areaText)
            self.area_output.setText(areaText)

            # 현재 온도
            nowTemperText = weatherSoup.select("div.temperature_text>strong")
            # print(nowTemperText[0].text.strip())
            nowTemperText = nowTemperText[0].text.strip()
            nowTemperText = nowTemperText[5:]  # 현재 온도 문자열을 제외한 온도값만 추출 슬라이싱
            print("현재 온도: ", nowTemperText)
            self.temper_output.setText(nowTemperText)
        except:
            pass

        try:
            # 어제와의 온도 비교
            yesterdayTemperText = (
                weatherSoup.find("p", {"class": "summary"}).text.strip()
            )
            # print(yesterdayTemperText)

            # 날씨 문자(맑음, 흐림, 비...)
            weatherText = (
                weatherSoup.find("span", {"class": "weather before_slash"}).text.strip()
            )
            print("오늘 날씨: ", weatherText)
            # self.weather_output.setText(weatherText)
            self.weather_image(weatherText)

            yesterdayTemperText = yesterdayTemperText.replace(weatherText, "").strip()
            # ex) "어제보다 1° 높아요  맑음" 에서 weatherText값인 "맑음"만 공백으로 변환한 후 strip() 적용
            # -> 맑음 만 제거
            print("어제와의 온도 비교: ", yesterdayTemperText)
            self.yesterday_output.setText(yesterdayTemperText)

            # 체감 온도
            senseTemperText = weatherSoup.find("dd", {"class": "desc"}).text.strip()
            print("체감 온도: ", senseTemperText)
            self.sense_temper_output.setText(senseTemperText)

            # 오늘 날씨 정보(미세먼지, 초미세먼지, 자외선...)
            todayWeatherList = weatherSoup.select("ul.today_chart_list > li")
            # print(todayWeatherList)

            # 미세먼지 정보
            dustInfo1 = todayWeatherList[0].find("span", {"class": "txt"}).text.strip()
            print("미세먼지: ", dustInfo1)
            self.dust1_output.setText(dustInfo1)

            # 초미세먼지 정보
            dustInfo2 = todayWeatherList[1].find("span", {"class": "txt"}).text.strip()
            print("초미세먼지: ", dustInfo2)
            self.dust2_output.setText(dustInfo2)
            self.area_input.setFocus()  # 입력창으로 커서가 이동

        except: # 해외 지역 날씨
            try:
                # 오늘 날씨(ex: 흐림, 맑음... )
                weatherText = weatherSoup.find("p", {"class": "summary"}).text.strip()
                senseTemperTextTemp = weatherSoup.select("p.summary > span.text")
                senseTemperTextTemp = senseTemperTextTemp[0].text.strip()
                # print(senseTemperTextTemp)
                weatherText = weatherText.replace(senseTemperTextTemp, "").strip()
                print("오늘 날씨: ", weatherText)
                # self.weather_output.setText(weatherText)
                self.weather_image(weatherText)

                # 체감 온도
                senseTemperText = weatherSoup.select("p.summary > span.text > em")
                # print(senseTemperText[0].text.strip())
                senseTemperText = senseTemperText[0].text.strip()
                print("체감 온도: ", senseTemperText)
                self.sense_temper_output.setText(senseTemperText)

                #해외 날씨에 없는 날씨 정보
                self.yesterday_output.setText("-")
                self.dust1_output.setText("-")
                self.dust2_output.setText("-")
                self.area_input.setFocus()  # 입력창으로 커서가 이동

            except:
                print(f"입력하신 {weatherArea} 지역은 날씨 조회가 되지 않는 지역입니다.")
                QMessageBox.warning(self, "경고!", f"입력하신 {weatherArea} 지역은 날씨 조회가 되지 않는 지역입니다.")
                self.area_input.clear()
                self.area_input.setFocus() # 입력창으로 커서가 이동


if __name__ == '__main__':
    app = QApplication(sys.argv)
    ex = WeatherApp()
    ex.show()
    sys.exit(app.exec_())  # 윈도우를 닫았을때 종료


