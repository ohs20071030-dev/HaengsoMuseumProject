
from graphics import *

win = GraphWin("행소박물관 학술조사 정보", 900, 650)
win.setBackground("white")

groups = [
    "1977~1979","1980~1982","1983~1985","1986~1988",
    "1989~1991","1992~1994","1995~1997","1998~2000","2001~2003"
]

data = {
    "1977~1979": {
        "발굴조사":[("고령 지산동 제45호분","대가야"),("고령 지산동 제32~35호분","대가야")],
        "지표조사":[("고령군 문화유적지표조사","-")]
    },
    "1980~1982": {"발굴조사":[], "지표조사":[]},
    "1983~1985": {
        "발굴조사":[("고령 본관동 제34~36호분","대가야")],
        "지표조사":[("고령 고아동벽화고분 정밀실측조사","-"),
                  ("가야 문화권 유적 정밀지표조사(고령군)","-")]
    },
    "1986~1988": {
        "발굴조사":[("성주 성산동 제38·39·57~59호분","성산가야"),
                  ("안동 지례리 지석묘군","청동기")],
        "지표조사":[("가야문화유적보존과 자연자원개발계획","-"),
                  ("김천 금릉지역 지표조사","-")]
    },
    "1989~1991": {
        "발굴조사":[("안동 지례리 지석묘군","청동기"),
                  ("경주 황성동 유적","청동기~원삼국"),
                  ("김천 송죽리 유적","신석기~청동기")],
        "지표조사":[("중앙고속도로 지표조사(대구-춘천간)","-")]
    },
    "1992~1994": {
        "발굴조사":[("김천 송죽리 유적","신석기~청동기")],
        "지표조사":[("성주 성산동고분군 정밀분포조사","-")]
    },
    "1995~1997": {
        "발굴조사":[("김천 교동 관아 객사유적","고려~조선")],
        "지표조사":[("성산가야 대형고분군 분포측량조사","-"),
                  ("성주군 농수로구간 유적 지표조사(1차)","-"),
                  ("고령군 문화유적분포지도 제작 지표조사","-"),
                  ("문화유적총람 CD-ROM 제작 조사","-"),
                  ("성주군 농수로구간 유적 지표조사(2차)","-"),
                  ("군위군 소보면 위성리 마애삼존불 실측 탁본 촬영조사","-")]
    },
    "1998~2000": {
        "발굴조사":[("대구 신당동 건물지","통일신라, 조선"),
                  ("고령 박곡리 가야고분","대가야")],
        "지표조사":[("군위군 소보면 위성리 마애삼존불 실측 탁본 촬영조사","-"),
                  ("합천군 문화유적 지표조사","-"),
                  ("성주 명포리 산 50-2 일원 문화재지표조사","-"),
                  ("성서캠퍼스내 동산의료원 신축예정부지 지표조사","-"),
                  ("선남 중소기업협동화단지조성예정지내 문화재지표조사","-"),
                  ("성주 수륜우회도로건설구간 문화재지표조사","-")]
    },
    "2001~2003": {
        "발굴조사":[],
        "지표조사":[("선남 용신리 공장부지내 문화재지표조사","-"),
                  ("칠곡종리2지구 토지구획정리부지내 문화재지표조사","-"),
                  ("왜관지구 토지구획정리부지내 문화재지표조사","-"),
                  ("구미 선산~도개간 국도4차로확장구간 문화재지표조사","-"),
                  ("성주 용암면 용정리 버섯재배사건립지 문화재지표조사","-"),
                  ("고령~성주간 국도4차로건설공사구간 문화재지표조사","-"),
                  ("북동중학교 및 대구논공초등학교예정부지 문화재지표조사","-"),
                  ("대구 시지동 190-1번지일대 신축건물부지 문화재지표조사","-"),
                  ("주 사곡중소기업단지조성지내 문화재지표조사","-")]
    }
}

def clear_screen():
    for item in win.items[:]:
        item.undraw()

def main_menu():
    clear_screen()
    Text(Point(450,40),"행소박물관 연도별 학술조사").draw(win)

    buttons=[]

    # 3열 x 3행 배치 (버튼이 모두 화면 안에 들어오도록 수정)
    start_x = 90
    start_y = 110
    button_w = 200
    button_h = 50
    gap_x = 30
    gap_y = 25

    for i, g in enumerate(groups):
        row = i // 3
        col = i % 3

        x1 = start_x + col * (button_w + gap_x)
        y1 = start_y + row * (button_h + gap_y)
        x2 = x1 + button_w
        y2 = y1 + button_h

        r = Rectangle(Point(x1, y1), Point(x2, y2))
        r.setFill("lightblue")
        r.draw(win)

        Text(Point((x1+x2)/2, (y1+y2)/2), g).draw(win)

        buttons.append((r, g))

    return buttons

while True:
    buttons=main_menu()
    click=win.getMouse()
    chosen=None

    for r,g in buttons:
        p1,p2=r.getP1(),r.getP2()
        if p1.getX()<=click.getX()<=p2.getX() and p1.getY()<=click.getY()<=p2.getY():
            chosen=g

    if not chosen:
        continue

    clear_screen()
    Text(Point(450,50),f"{chosen} 선택").draw(win)

    b1=Rectangle(Point(220,150),Point(420,220))
    b1.setFill("lightgreen"); b1.draw(win)
    Text(Point(320,185),"발굴조사").draw(win)

    b2=Rectangle(Point(480,150),Point(680,220))
    b2.setFill("khaki"); b2.draw(win)
    Text(Point(580,185),"지표조사").draw(win)

    back=Rectangle(Point(50,580),Point(180,620))
    back.draw(win)
    Text(Point(115,600),"뒤로가기").draw(win)

    c=win.getMouse()
    x,y=c.getX(),c.getY()

    if 50<=x<=180 and 580<=y<=620:
        continue

    category=None
    if 220<=x<=420 and 150<=y<=220:
        category="발굴조사"
    elif 480<=x<=680 and 150<=y<=220:
        category="지표조사"

    if not category:
        continue

    clear_screen()
    Text(Point(450,40),f"{chosen} {category}").draw(win)

    text=f"[{category}]\n\n"
    records=data[chosen][category]

    if not records:
        text+="자료 없음"
    else:
        for name,age in records:
            text+=f"조사명: {name}\n"
            if age != "-":
                text+=f"시대: {age}\n"
            text+="\n"

    t=Text(Point(450,320),text)
    t.setSize(10)
    t.draw(win)

    Text(Point(450,610),"클릭하면 메인 화면으로").draw(win)
    win.getMouse()
