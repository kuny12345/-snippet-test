from PIL import Image, ImageDraw, ImageFont

FONT = "C:/Windows/Fonts/malgun.ttf"
FONT_B = "C:/Windows/Fonts/malgunbd.ttf"
W, H = 380, 336
OUT = "C:/Users/kuny1/snippet-test/img/"

def base(title):
    img = Image.new("RGB", (W, H), (245, 247, 250))
    d = ImageDraw.Draw(img)
    d.rectangle([(0, 0), (W, 60)], fill=(40, 90, 160))
    d.text((20, 16), title, font=ImageFont.truetype(FONT_B, 22), fill=(255, 255, 255))
    return img, d

def caption(d, line1, line2):
    f = ImageFont.truetype(FONT, 13)
    f2 = ImageFont.truetype(FONT, 12)
    d.text((20, 280), line1, font=f, fill=(60, 60, 60))
    d.text((20, 305), line2, font=f2, fill=(120, 120, 120))


def rounded_shoulder():
    img, d = base("라운드숄더증후군")
    cx, cy = W // 2, 200
    d.ellipse([(cx-60, cy-80), (cx+60, cy+40)], fill=(255,220,200), outline=(180,120,90), width=2)
    d.ellipse([(cx-100, cy-20), (cx-40, cy+40)], fill=(255,220,200), outline=(180,120,90), width=2)
    d.ellipse([(cx+40, cy-20), (cx+100, cy+40)], fill=(255,220,200), outline=(180,120,90), width=2)
    d.line([(cx-110, cy+60), (cx-60, cy+30), (cx, cy+50), (cx+60, cy+30), (cx+110, cy+60)], fill=(200,80,80), width=4)
    caption(d, "어깨가 앞으로 말린 자세 (둥근 어깨)", "라운드숄더 자세 예시")
    img.save(OUT + "rounded-shoulder.png", "PNG", optimize=True)


def text_neck():
    img, d = base("거북목증후군")
    bx, by = 200, 230
    d.rectangle([(bx-80, by-10), (bx+80, by+50)], fill=(220,200,170), outline=(150,110,70), width=2)
    d.line([(bx, by-10), (bx+50, by-70)], fill=(150,110,70), width=10)
    d.ellipse([(bx+30, by-110), (bx+90, by-50)], fill=(255,220,200), outline=(150,110,70), width=2)
    d.line([(bx-60, by-10), (bx-10, by-50), (bx, by-10)], fill=(120,160,200), width=2)
    caption(d, "목이 앞으로 빠진 자세 (거북목)", "정상 정렬 vs 거북목 비교")
    img.save(OUT + "text-neck.png", "PNG", optimize=True)


def plantar_fasciitis():
    img, d = base("족저근막염")
    fx, fy = 80, 200
    d.polygon([(fx, fy), (fx+200, fy-20), (fx+260, fy+10), (fx+250, fy+50), (fx+30, fy+60)],
              fill=(255,220,200), outline=(180,120,90), width=2)
    d.line([(fx+20, fy+45), (fx+240, fy+30)], fill=(120,80,40), width=2)
    d.ellipse([(fx+10, fy+30), (fx+70, fy+70)], outline=(220,40,40), width=4)
    d.ellipse([(fx+25, fy+45), (fx+55, fy+60)], fill=(255,80,80))
    caption(d, "발뒤꿈치 통증 (족저근막 염증)", "족저근막염 통증 위치")
    img.save(OUT + "plantar-fasciitis.png", "PNG", optimize=True)


def carpal_tunnel():
    img, d = base("손목터널증후군")
    px, py = 100, 180
    d.rectangle([(px, py), (px+60, py+90)], fill=(255,220,200), outline=(180,120,90), width=2)
    for i, h in enumerate([40, 60, 65, 55]):
        x = px + 8 + i*13
        d.rectangle([(x, py-h), (x+10, py)], fill=(255,220,200), outline=(180,120,90), width=2)
    d.rectangle([(px-5, py+30), (px+65, py+50)], outline=(220,40,40), width=3)
    d.line([(px+30, py+15), (px+30, py+85)], fill=(255,200,40), width=3)
    d.text((px+80, py+30), "정중신경 압박", font=ImageFont.truetype(FONT, 14), fill=(180,40,40))
    caption(d, "손목 터널 내 정중신경 압박", "손목터널증후군 부위")
    img.save(OUT + "carpal-tunnel.png", "PNG", optimize=True)


def tennis_elbow():
    img, d = base("테니스엘보(외측상과염)")
    ux, uy = 70, 130
    d.rectangle([(ux, uy), (ux+150, uy+50)], fill=(255,220,200), outline=(180,120,90), width=2)
    fx, fy = ux+150, uy+25
    d.line([(fx, fy), (fx+170, fy+50)], fill=(180,120,90), width=40)
    d.line([(fx, fy), (fx+170, fy+50)], fill=(255,220,200), width=36)
    cx, cy = ux+150, uy+25
    d.ellipse([(cx-22, cy-22), (cx+22, cy+22)], fill=(255,220,200), outline=(180,120,90), width=2)
    d.ellipse([(cx-12, cy-26), (cx+12, cy-2)], outline=(220,40,40), width=4)
    d.ellipse([(cx-6, cy-20), (cx+6, cy-8)], fill=(255,80,80))
    d.text((cx+30, cy-30), "외측 통증", font=ImageFont.truetype(FONT, 14), fill=(180,40,40))
    caption(d, "팔꿈치 바깥쪽 통증 (외측상과염)", "테니스엘보 통증 위치")
    img.save(OUT + "tennis-elbow.png", "PNG", optimize=True)


rounded_shoulder()
text_neck()
plantar_fasciitis()
carpal_tunnel()
tennis_elbow()
print("5 images saved")
