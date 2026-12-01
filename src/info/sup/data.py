# 연습용 작은 데이터 파일 (실행 폴더에 만들어 두고 read_csv로 읽는다)
import os
FILES = {
'titanic.csv': """PassengerId,Survived,Pclass,Name,Sex,Age,Fare
1,0,3,Braund,male,22,7.25
2,1,1,Cumings,female,38,71.28
3,1,3,Heikkinen,female,26,7.92
4,1,1,Futrelle,female,35,53.1
5,0,3,Allen,male,35,8.05
6,0,3,Moran,male,,8.46
7,0,1,McCarthy,male,54,51.86
8,1,2,Nasser,female,,30.07
""",
'ramen.csv': """Brand,Style,Country,Stars
Nissin,Cup,Japan,3.75
Samyang,Pack,South Korea,4.5
Nongshim,Pack,South Korea,Unrated
Maruchan,Cup,USA,3.25
Nissin,Pack,United States,4
Paldo,Bowl,South Korea,3.5
Ottogi,Pack, South Korea,5
Indomie,Pack,Indonesia,4.25
""",
'quake.csv': """time,mag,depth,place
2024-01-03,6.4,35,"Hualien, Taiwan"
2024-01-09,5.1,10,"Kanto, Japan"
2024-02-11,7.1,20,"Noto, Japan"
2024-03-05,4.8,12,"Alaska, USA"
2024-03-21,6.0,8,"California, USA"
2024-04-02,5.6,60,"Luzon, Philippines"
2024-04-18,6.8,15,"Kyushu, Japan"
2024-05-07,4.5,5,"Nevada, USA"
""",
'inflammation.csv': """0,1,3,2,1,0
0,2,4,5,2,1
1,1,2,6,3,0
0,3,5,4,4,2
""",
'seoul_temp.csv': "날짜,지점,평균기온,최저기온,최고기온\n\t2010-01-01,108,-3.2,-7.1,1.0\n\t2010-01-02,108,-1.5,-4.8,2.9\n\t2010-07-31,108,28.4,24.9,33.1\n\t2011-01-01,108,-6.4,-10.2,-1.7\n\t2011-08-01,108,26.9,23.5,31.2\n\t2011-08-02,108,,24.0,30.8\n\t,,,,\n",
'rain.csv': """날짜,강수량
2024-07-01,12.5
2024-07-02,
2024-07-03,30.0
2024-07-04,
2024-07-05,
2024-07-06,7.5
""",
}
def make(d):
    os.makedirs(d, exist_ok=True)
    for k, v in FILES.items():
        open(os.path.join(d, k), 'w', encoding='utf-8').write(v)
