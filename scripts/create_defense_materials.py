from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.enum.shapes import MSO_SHAPE, MSO_CONNECTOR
from pptx.enum.dml import MSO_LINE_DASH_STYLE
from pptx.enum.text import MSO_AUTO_SIZE
from docx import Document
from docx.shared import Inches as DInches, Pt as DPt, RGBColor as DRGB
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT, WD_CELL_VERTICAL_ALIGNMENT
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.enum.section import WD_SECTION
from pathlib import Path
import math, os, textwrap

OUT = Path(os.environ.get('P13_OUTPUT_DIR', str(Path(__file__).resolve().parents[1] / 'docs' / 'deliverables')))
OUT.mkdir(parents=True, exist_ok=True)
PPT_PATH = OUT / 'BLM602_P13_Savunma_Sunumu.pptx'
DOC_PATH = OUT / 'BLM602_P13_Konusma_Metni.docx'

# Theme
NAVY = '0B1726'
PANEL = '14263A'
PANEL2 = '1A3047'
TEAL = '4ED6D0'
TEAL_D = '259E9B'
GOLD = 'F5C46B'
WHITE = 'F4F7FA'
MUTED = 'A9B8C8'
RED = 'FF7C83'
GREEN = '79D6A3'
FONT = 'DejaVu Sans'

prs = Presentation()
prs.slide_width = Inches(13.333)
prs.slide_height = Inches(7.5)
blank = prs.slide_layouts[6]

# Helpers
def rgb(hexv):
    return RGBColor.from_string(hexv)

def set_bg(slide, color=NAVY):
    fill = slide.background.fill
    fill.solid(); fill.fore_color.rgb = rgb(color)

def add_shape(slide, x, y, w, h, fill=PANEL, line=None, radius=True, transparency=0):
    shp = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE if radius else MSO_SHAPE.RECTANGLE,
                                 Inches(x), Inches(y), Inches(w), Inches(h))
    shp.fill.solid(); shp.fill.fore_color.rgb = rgb(fill)
    shp.fill.transparency = transparency
    if line:
        shp.line.color.rgb = rgb(line); shp.line.width = Pt(1)
    else:
        shp.line.fill.background()
    if radius:
        try: shp.adjustments[0] = 0.12
        except Exception: pass
    return shp

def add_text(slide, text, x, y, w, h, size=16, color=WHITE, bold=False,
             align=PP_ALIGN.LEFT, valign=MSO_ANCHOR.TOP, margin=0.04,
             font=FONT, italic=False, fit=True):
    box = slide.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h))
    tf = box.text_frame
    tf.clear()
    tf.margin_left = Inches(margin); tf.margin_right = Inches(margin)
    tf.margin_top = Inches(margin); tf.margin_bottom = Inches(margin)
    tf.vertical_anchor = valign
    if fit:
        tf.auto_size = MSO_AUTO_SIZE.TEXT_TO_FIT_SHAPE
    for i, line in enumerate(str(text).split('\n')):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        p.alignment = align
        p.space_after = Pt(3)
        r = p.add_run(); r.text = line
        r.font.name = font; r.font.size = Pt(size); r.font.bold = bold
        r.font.italic = italic; r.font.color.rgb = rgb(color)
    return box

def add_rich_lines(slide, lines, x, y, w, h, size=16, color=WHITE, bullet_color=TEAL, spacing=8):
    box = slide.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h))
    tf = box.text_frame; tf.clear(); tf.word_wrap = True
    tf.margin_left = Inches(0.06); tf.margin_right = Inches(0.06)
    tf.margin_top = Inches(0.04); tf.margin_bottom = Inches(0.02)
    tf.auto_size = MSO_AUTO_SIZE.TEXT_TO_FIT_SHAPE
    for i, line in enumerate(lines):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        p.space_after = Pt(spacing)
        p.level = 0
        r0 = p.add_run(); r0.text = '•  '
        r0.font.name = FONT; r0.font.size = Pt(size); r0.font.bold = True; r0.font.color.rgb = rgb(bullet_color)
        r = p.add_run(); r.text = line
        r.font.name = FONT; r.font.size = Pt(size); r.font.color.rgb = rgb(color)
    return box

def add_title(slide, kicker, title, subtitle=None, num=None):
    add_text(slide, kicker.upper(), 0.62, 0.30, 5.2, 0.26, 9, TEAL, True)
    add_text(slide, title, 0.62, 0.67, 12.05, 0.58, 27, WHITE, True)
    if subtitle:
        add_text(slide, subtitle, 0.65, 1.28, 12.0, 0.38, 11, MUTED)
    # footer line and label
    slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0.62), Inches(7.12), Inches(12.05), Inches(0.012)).fill.solid()
    slide.shapes[-1].fill.fore_color.rgb = rgb('2C4054'); slide.shapes[-1].line.fill.background()
    add_text(slide, 'BLM602  •  P13  •  KABLOSUZ AĞ DAYANIKLILIĞI', 0.65, 7.18, 8.7, 0.16, 7.5, MUTED)
    if num is not None:
        add_text(slide, f'{num:02d}', 12.0, 7.16, 0.55, 0.18, 8, TEAL, True, align=PP_ALIGN.RIGHT)

def add_card(slide, x, y, w, h, title, body=None, accent=TEAL, title_size=15, body_size=12):
    add_shape(slide, x, y, w, h, PANEL, line='263B50')
    add_shape(slide, x, y, 0.06, h, accent, line=accent, radius=False)
    add_text(slide, title, x+0.20, y+0.16, w-0.38, 0.36, title_size, WHITE, True)
    if body:
        add_text(slide, body, x+0.20, y+0.62, w-0.38, h-0.76, body_size, MUTED)

def add_line(slide, x1, y1, x2, y2, color=TEAL, width=2, dash=None, arrow=False):
    sh = slide.shapes.add_connector(MSO_CONNECTOR.STRAIGHT, Inches(x1), Inches(y1), Inches(x2), Inches(y2))
    sh.line.color.rgb = rgb(color); sh.line.width = Pt(width)
    if dash:
        sh.line.dash_style = dash
    if arrow:
        try: sh.line.end_arrowhead = True
        except Exception: pass
    return sh

def node(slide, x, y, label, color=TEAL, r=0.42):
    s = slide.shapes.add_shape(MSO_SHAPE.OVAL, Inches(x-r), Inches(y-r), Inches(2*r), Inches(2*r))
    s.fill.solid(); s.fill.fore_color.rgb = rgb(color); s.line.color.rgb = rgb(WHITE); s.line.width = Pt(1.1)
    add_text(slide, str(label), x-r, y-r+0.03, 2*r, 2*r-0.03, 12, NAVY, True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, margin=0)

def graph_diagram(slide, x0, y0, scale=1.0, mode='backup'):
    # 6 node example; positions relative
    pts={0:(x0+0.5*scale,y0+0.7*scale),1:(x0+2.0*scale,y0+0.2*scale),2:(x0+3.5*scale,y0+0.7*scale),3:(x0+3.5*scale,y0+2.3*scale),4:(x0+2.0*scale,y0+2.8*scale),5:(x0+0.5*scale,y0+2.3*scale)}
    cycle=[(0,1),(1,2),(2,3),(3,4),(4,5),(5,0)]
    for a,b in cycle: add_line(slide,*pts[a],*pts[b],color='71869B',width=2.1)
    if mode in ('backup','pruned'):
        add_line(slide,*pts[0],*pts[3],color=TEAL,width=3)
    if mode=='bridge':
        # draw path only to make bridge edges visible
        pass
    for i,(xx,yy) in pts.items(): node(slide,xx,yy,i,TEAL if i not in (0,3) else GOLD,0.34*scale)
    if mode=='backup':
        add_text(slide,'Yedek kenar',x0+2.9*scale,y0+1.45*scale,1.25*scale,0.24*scale,9,TEAL,True,align=PP_ALIGN.CENTER)
    return pts

# Slide 1 - Cover
s=prs.slides.add_slide(blank); set_bg(s)
# decorative blocks
add_shape(s, 9.62, 0.0, 3.68, 7.5, '10273B', line=None, radius=False)
# abstract network motif
coords=[(10.45,1.25),(11.75,0.85),(12.55,2.1),(11.4,3.05),(12.45,4.55),(10.65,5.2),(11.55,6.35)]
for a,b in [(0,1),(1,2),(2,3),(3,4),(4,5),(5,6),(0,5),(1,3),(3,5)]: add_line(s,*coords[a],*coords[b],color='2D5369',width=1.5)
for i,(x,y) in enumerate(coords): node(s,x,y,i,TEAL if i%2==0 else GOLD,0.13)
add_text(s,'BLM602  |  2026–2027 GÜZ',0.78,0.72,6.5,0.32,11,TEAL,True)
add_text(s,'KABLOSUZ AĞLARDA\nBAĞLANTI DAYANIKLILIĞI',0.78,1.48,8.6,1.5,31,WHITE,True)
add_text(s,'COST231 / NLOS RF arıza enjeksiyonu, seyrek budama\nve dağıtık cebirsel bağlantılılık (λ₂)',0.82,3.28,8.1,0.9,17,MUTED)
add_shape(s,0.82,4.65,5.1,0.68,PANEL,line='2B4258')
add_text(s,'TARJAN  +  LOG-DIJKSTRA  +  MKA  +  λ₂',1.02,4.84,4.7,0.28,12,TEAL,True,align=PP_ALIGN.CENTER)
add_text(s,'Hazırlayan: Haluk Can Sarıöz',0.82,6.36,5.5,0.32,12,WHITE,True)
add_text(s,'Teknik proje savunması  •  Python / C++20 / CSV',0.82,6.73,6.4,0.25,9,MUTED)

# Slide 2
s=prs.slides.add_slide(blank); set_bg(s); add_title(s,'01  |  Problem','Kablosuz ağda tek bağlantı arızası neden önemli?','Ağ dayanıklılığı yalnızca kapsama alanı değil, alternatif yol bulunabilmesidir.',2)
add_card(s,0.7,1.9,3.75,3.55,'Fiziksel ortam','Beton duvarlar, bina geometrisi, mesafe ve girişim RF bağlantı kalitesini düşürür.',GOLD,16,13)
add_card(s,4.78,1.9,3.75,3.55,'Topolojik etki','Zayıflayan bir bağlantı koparsa bazı düğümler ağın geri kalanından ayrılabilir.',RED,16,13)
add_card(s,8.86,1.9,3.75,3.55,'Sistem ihtiyacı','Ağın arıza öncesinde kritik kenarları tanıması ve yedek bağlantıları değerlendirmesi gerekir.',TEAL,16,13)
add_text(s,'Proje sorusu',0.9,5.95,1.5,0.25,10,TEAL,True)
add_text(s,'RF koşulları kötüleştiğinde ağ bağlantısını ölçebilir, kritik kenarları bulabilir ve tek kenar arızasına karşı alternatif topoloji oluşturabilir miyiz?',2.15,5.83,10.3,0.62,16,WHITE,True)

# Slide 3
s=prs.slides.add_slide(blank); set_bg(s); add_title(s,'02  |  Hedef','Projenin amacı ve kapsamı','Fiziksel RF modelinden grafik algoritmalarına uzanan tekrarlanabilir bir deney zinciri.',3)
add_card(s,0.72,1.85,5.85,2.05,'1. Modelle','Düğümler erişim noktaları / sensörler; kenarlar kablosuz bağlantılar. Kenar güvenilirliği p olasılığıyla temsil edilir.',TEAL,15,12)
add_card(s,6.78,1.85,5.85,2.05,'2. Arıza üret','COST231-Hata açık alan yol kaybı ve ayrıca tanımlanmış duvar kayıplarıyla NLOS senaryosu oluştur.',GOLD,15,12)
add_card(s,0.72,4.15,5.85,2.05,'3. Dayanıklılığı artır','Tarjan ile köprüleri bul; Kruskal omurgasını yedek kenarlarla güçlendir; budama sırasında köprüsüzlüğü koru.',RED,15,12)
add_card(s,6.78,4.15,5.85,2.05,'4. Ölç ve doğrula','λ₂, bileşen sayısı, köprü sayısı, çalışma süresi ve bellek ölçülerini raporla.',TEAL,15,12)

# Slide 4 pipeline
s=prs.slides.add_slide(blank); set_bg(s); add_title(s,'03  |  Sistem akışı','Uçtan uca işleme hattı','Her katman, bir sonraki algoritmanın kullanacağı ölçülebilir girdiyi üretir.',4)
steps=[('RF\nparametreleri','f, d, h, duvar\nkayıpları',GOLD),('Bağlantı\ngüvenilirliği','SNR → p\n0 < p ≤ 1',TEAL),('Graf\nmodeli','G = (V, E, p)\nCSV giriş',TEAL),('Dayanıklılık\nalgoritmaları','Tarjan · MKA\nbudama',RED),('Bağlantılılık\nanalizi','λ₂ · yollar\nmetrikler',GOLD),('Kanıt','CSV · JSON\nCI testleri',TEAL)]
start=0.65; w=1.88; gap=0.23
for i,(t,b,c) in enumerate(steps):
    x=start+i*(w+gap)
    add_shape(s,x,2.35,w,2.3,PANEL,line='2B4258')
    add_shape(s,x,2.35,w,0.08,c,line=c,radius=False)
    add_text(s,t,x+0.12,2.7,w-0.24,0.68,14,WHITE,True,align=PP_ALIGN.CENTER)
    add_text(s,b,x+0.10,3.55,w-0.20,0.55,10,MUTED,align=PP_ALIGN.CENTER)
    if i<5: add_text(s,'→',x+w+0.01,3.2,gap-0.02,0.38,19,TEAL,True,align=PP_ALIGN.CENTER)
add_text(s,'Temel ilke: Model varsayımını, algoritma çıktısını ve ölçüm kanıtını birbirinden ayrı tutmak.',0.9,5.55,11.7,0.5,16,TEAL,True,align=PP_ALIGN.CENTER)

# Slide 5 graph model
s=prs.slides.add_slide(blank); set_bg(s); add_title(s,'04  |  Çizge modeli','Kablosuz ağın çizge karşılığı','Mevcut referans uygulama yönsüz ve basit çizge varsayar; paralel kenar ve öz-döngü desteklenmez.',5)
# left graph
add_shape(s,0.72,1.9,6.0,4.65,PANEL,line='263B50')
pts={0:(1.55,3.0),1:(3.15,2.45),2:(4.85,3.05),3:(4.85,4.95),4:(3.15,5.5),5:(1.55,4.95)}
for a,b in [(0,1),(1,2),(2,3),(3,4),(4,5),(5,0),(0,2),(1,4)]: add_line(s,*pts[a],*pts[b],color='5D758C',width=2)
for i,(x,y) in pts.items(): node(s,x,y,i,TEAL if i not in (0,3) else GOLD,0.32)
add_text(s,'pᵢⱼ',2.15,2.25,0.65,0.25,10,TEAL,True)
add_text(s,'Her kenar için başarı olasılığı',1.2,5.98,4.9,0.28,10,MUTED,align=PP_ALIGN.CENTER)
add_card(s,7.02,1.92,5.55,1.25,'V — Düğümler','Sensör, yönlendirici veya erişim noktası.',TEAL,14,11)
add_card(s,7.02,3.35,5.55,1.25,'E — Kenarlar','İki düğüm arasında kurulmuş kablosuz bağlantı.',GOLD,14,11)
add_card(s,7.02,4.78,5.55,1.25,'p(u,v) — Güvenilirlik','Bağlantı başarılı iletim olasılığı; çizgede 0 < p ≤ 1.',TEAL,14,11)

# Slide 6 RF formula
s=prs.slides.add_slide(blank); set_bg(s); add_title(s,'05  |  RF modeli','COST231-Hata ve NLOS kaybı','COST231-Hata açık alan makro-hücresel yol kaybı tahminidir; duvar kaybı ayrıca eklenir.',6)
add_shape(s,0.72,1.85,7.35,2.05,PANEL,line='263B50')
formula='L = 46.3 + 33.9 log₁₀(f) − 13.82 log₁₀(hᵦ) − a(hₘ)\n    + (44.9 − 6.55 log₁₀(hᵦ)) log₁₀(d) + Cₘ'
add_text(s,formula,0.98,2.25,6.85,0.95,17,WHITE,True,align=PP_ALIGN.CENTER,valign=MSO_ANCHOR.MIDDLE)
add_text(s,'f: MHz   •   d: km   •   hᵦ / hₘ: metre   •   Cₘ: şehir düzeltmesi',1.05,3.35,6.7,0.26,9,MUTED,align=PP_ALIGN.CENTER)
add_card(s,8.35,1.85,4.25,2.05,'Model geçerlilik aralığı','f = 1500–2000 MHz\nd = 1–20 km\nhᵦ = 30–200 m\nhₘ = 1–10 m',GOLD,14,11)
add_shape(s,0.72,4.22,11.88,1.82,PANEL2,line='2D4A61')
add_text(s,'NLOS için ayrı duvar terimi',0.98,4.48,3.5,0.32,14,TEAL,True)
add_text(s,'L_toplam = L_C231-Hata + Σ L_duvar',4.2,4.47,7.95,0.42,19,WHITE,True,align=PP_ALIGN.CENTER)
add_text(s,'Bu uygulama COST231-Hata + senaryo duvar kaybı uzantısıdır; tam COST231 Multi-Wall veya Walfisch–Ikegami uygulaması değildir.',1.0,5.28,11.2,0.42,10,MUTED,italic=True,align=PP_ALIGN.CENTER)

# Slide 7 SNR probability
s=prs.slides.add_slide(blank); set_bg(s); add_title(s,'06  |  Link bütçesi','RF kaybı nasıl kenar ağırlığına dönüşür?','Fiziksel link bütçesi bir başarı olasılığına çevrilir; olasılık daha sonra çizge algoritmalarına aktarılır.',7)
add_card(s,0.72,1.95,3.6,1.55,'Alınan güç','RSSI = Pₜ + Gₜ + Gᵣ − L_yol − L_duvar',GOLD,14,12)
add_card(s,4.86,1.95,3.6,1.55,'Sinyal-gürültü oranı','SNR = RSSI − N₀',TEAL,14,12)
add_card(s,9.0,1.95,3.6,1.55,'Başarı olasılığı','p = 1 / (1 + e^(−z))',TEAL,14,12)
add_line(s,4.34,2.72,4.78,2.72,color=TEAL,width=2,arrow=True)
add_line(s,8.48,2.72,8.92,2.72,color=TEAL,width=2,arrow=True)
add_shape(s,0.92,4.05,11.48,1.65,PANEL,line='263B50')
add_text(s,'z = (SNR − γ) / s',1.25,4.35,4.25,0.43,18,WHITE,True,align=PP_ALIGN.CENTER)
add_text(s,'γ: gerekli SNR eşiği     •     s: geçiş genişliği',1.2,4.98,4.35,0.28,10,MUTED,align=PP_ALIGN.CENTER)
add_text(s,'Önemli varsayım',6.0,4.32,2.0,0.30,12,GOLD,True)
add_text(s,'Lojistik eğri bir senaryo modelidir; belirli bir modem için ölçülmüş paket hata eğrisi değildir. Saha iddiası için kalibrasyon gerekir.',7.85,4.23,4.0,0.86,11,MUTED)

# Slide 8 fault injection
s=prs.slides.add_slide(blank); set_bg(s); add_title(s,'07  |  Arıza enjeksiyonu','NLOS etkisi çizgeyi nasıl değiştirir?','Ek duvar kaybı seçilen kenarların başarı olasılığını düşürür; eşik altındaki bağlantı grafikten çıkarılır.',8)
# before / after small drawings
add_shape(s,0.75,1.93,5.7,4.35,PANEL,line='263B50'); add_text(s,'Önce: normal bağlantı',1.0,2.16,4.9,0.35,14,WHITE,True)
# graph before
p1={0:(1.65,3.35),1:(3.0,2.95),2:(4.55,3.35),3:(4.55,4.95),4:(3.0,5.35),5:(1.65,4.95)}
for a,b in [(0,1),(1,2),(2,3),(3,4),(4,5),(5,0),(0,3)]: add_line(s,*p1[a],*p1[b],color=TEAL if (a,b)==(0,3) else '748A9E',width=2.2)
for i,(x,y) in p1.items(): node(s,x,y,i,TEAL,0.27)
add_shape(s,6.82,1.93,5.75,4.35,PANEL,line='263B50'); add_text(s,'Sonra: NLOS / link zayıflaması',7.08,2.16,5.1,0.35,14,WHITE,True)
p2={i:(x+6.0,y) for i,(x,y) in p1.items()}
for a,b in [(0,1),(1,2),(2,3),(3,4),(4,5),(5,0)]: add_line(s,*p2[a],*p2[b],color='748A9E',width=2.2)
add_line(s,*p2[0],*p2[3],color=RED,width=2.8,dash=MSO_LINE_DASH_STYLE.DASH)
for i,(x,y) in p2.items(): node(s,x,y,i,TEAL,0.27)
add_text(s,'Zayıflayan bağlantı',8.28,4.05,2.15,0.25,9,RED,True,align=PP_ALIGN.CENTER)
add_text(s,'Arızanın topolojik sonucu köprü sayısı, bileşen sayısı ve alternatif yol varlığı üzerinden ölçülür.',1.0,6.45,11.2,0.28,11,TEAL,True,align=PP_ALIGN.CENTER)

# Slide 9 Tarjan
s=prs.slides.add_slide(blank); set_bg(s); add_title(s,'08  |  Algoritma 1','Tarjan: kritik kenarları bulma','Köprü, kaldırıldığında bağlı bileşen sayısını artıran kenardır.',9)
add_shape(s,0.78,1.9,5.2,4.55,PANEL,line='263B50')
# bridge path diagram
px=[1.45,2.55,3.65,4.75]; py=[3.8]*4
for i in range(3): add_line(s,px[i],py[i],px[i+1],py[i],color=RED,width=3)
for i,(x,y) in enumerate(zip(px,py)): node(s,x,y,i,GOLD if i in (1,2) else TEAL,0.34)
add_text(s,'Her kenar köprü',1.2,4.62,4.25,0.28,12,RED,True,align=PP_ALIGN.CENTER)
add_text(s,'Tek kenar kaldırılırsa ağ iki parçaya ayrılır.',1.1,5.15,4.45,0.45,10,MUTED,align=PP_ALIGN.CENTER)
add_card(s,6.35,1.9,6.1,1.3,'DFS keşif zamanı — disc[u]','Düğüm u ilk ziyaret edildiğinde verilen sıra numarası.',TEAL,13,11)
add_card(s,6.35,3.38,6.1,1.3,'low[u]','u alt ağacından geri kenarlarla ulaşılabilen en küçük keşif zamanı.',GOLD,13,11)
add_shape(s,6.35,4.9,6.1,1.1,PANEL2,line='2D4A61')
add_text(s,'low[v] > disc[u]  ⇒  (u,v) köprüdür',6.58,5.2,5.6,0.42,17,WHITE,True,align=PP_ALIGN.CENTER)
add_text(s,'İteratif DFS uygulamasında zaman karmaşıklığı: O(V + E)',6.5,6.38,5.9,0.25,10,TEAL,True,align=PP_ALIGN.CENTER)

# Slide 10 Dijkstra
s=prs.slides.add_slide(blank); set_bg(s); add_title(s,'09  |  Algoritma 2','Log-Dijkstra: en güvenilir yolu seçme','Bağlantı olasılıklarının çarpımı, negatif log dönüşümüyle toplanabilir kenar maliyetine dönüşür.',10)
add_shape(s,0.76,1.95,5.55,3.95,PANEL,line='263B50')
add_text(s,'Yol güvenilirliği',1.1,2.25,4.8,0.3,14,TEAL,True,align=PP_ALIGN.CENTER)
add_text(s,'P(yol) = ∏ pᵢ',1.25,2.92,4.5,0.48,21,WHITE,True,align=PP_ALIGN.CENTER)
add_text(s,'Örnek: 0.90 × 0.90 = 0.81',1.0,3.68,5.05,0.34,12,MUTED,align=PP_ALIGN.CENTER)
add_text(s,'Her kenar maliyeti',1.1,4.45,4.8,0.3,14,GOLD,True,align=PP_ALIGN.CENTER)
add_text(s,'wᵢ = −ln(pᵢ)',1.25,4.92,4.5,0.45,21,WHITE,True,align=PP_ALIGN.CENTER)
add_shape(s,6.65,1.95,5.85,3.95,PANEL,line='263B50')
add_text(s,'Dönüşümün sonucu',6.98,2.25,5.1,0.3,14,TEAL,True,align=PP_ALIGN.CENTER)
add_text(s,'−ln(P(yol)) = Σ −ln(pᵢ)',7.0,2.92,5.0,0.48,18,WHITE,True,align=PP_ALIGN.CENTER)
add_text(s,'Maliyet toplamını minimize etmek,\nyol başarı olasılığının çarpımını maksimize eder.',7.05,3.72,4.95,0.7,12,MUTED,align=PP_ALIGN.CENTER)
add_text(s,'0 < p ≤ 1 ⇒ w ≥ 0; Dijkstra için negatif olmayan ağırlık koşulu sağlanır.',7.02,4.9,5.0,0.55,11,GOLD,True,align=PP_ALIGN.CENTER)
add_text(s,'İkili yığınla karmaşıklık: O((V + E) log V)',1.2,6.26,11.0,0.3,12,TEAL,True,align=PP_ALIGN.CENTER)

# Slide 11 MST and issue
s=prs.slides.add_slide(blank); set_bg(s); add_title(s,'10  |  Kritik tasarım noktası','MST tek başına dayanıklılık sağlamaz','Minimum spanning tree bağlantıyı korur; ancak tek kenar arızasına karşı yedeklilik içermez.',11)
add_shape(s,0.78,1.92,5.65,4.48,PANEL,line='263B50')
add_text(s,'MST = ağaç',1.08,2.2,4.9,0.34,15,WHITE,True,align=PP_ALIGN.CENTER)
# tree drawing
pts={0:(1.75,3.35),1:(3.1,2.95),2:(4.55,3.35),3:(3.1,4.55)}
for a,b in [(0,1),(1,2),(1,3)]: add_line(s,*pts[a],*pts[b],color=RED,width=3)
for i,(x,y) in pts.items(): node(s,x,y,i,GOLD,0.31)
add_text(s,'V > 1 için |E_MST| = V − 1',1.05,5.25,5.0,0.28,12,GOLD,True,align=PP_ALIGN.CENTER)
add_text(s,'Ağaçtaki her kenar köprüdür.',1.05,5.72,5.0,0.28,11,RED,True,align=PP_ALIGN.CENTER)
add_shape(s,6.75,1.92,5.75,4.48,PANEL2,line='2D4A61')
add_text(s,'Dolayısıyla yanlış işlem sırası',7.08,2.24,5.1,0.34,14,RED,True,align=PP_ALIGN.CENTER)
add_text(s,'MST oluştur\n↓\nKöprüleri sil\n↓\nBağlantı kaybolur',7.3,2.95,4.6,1.7,18,WHITE,True,align=PP_ALIGN.CENTER)
add_text(s,'Doğru yaklaşım: MST başlangıç omurgasıdır; orijinal grafın MST dışı kenarları yedek bağlantı adayıdır.',7.15,5.2,4.95,0.8,11,TEAL,True,align=PP_ALIGN.CENTER)

# Slide 12 augmentation pruning
s=prs.slides.add_slide(blank); set_bg(s); add_title(s,'11  |  Seyrek dayanıklılık','Yedek kenar ekleme ve köprüsüz budama','İki aşama da her işlemden sonra köprü kontrolünü esas alır.',12)
add_card(s,0.75,1.92,3.78,3.95,'A. Başlangıç omurgası','Kruskal ile düşük maliyetli MST elde edilir. Bu aşama yalnızca bağlantıyı garanti eder.',GOLD,15,12)
add_card(s,4.78,1.92,3.78,3.95,'B. Yedeklilik ekle','Köprülerin oluşturduğu kesiti geçen, orijinal graf içindeki uygun en düşük maliyetli kenar eklenir. Tarjan tekrar çalıştırılır.',TEAL,15,12)
add_card(s,8.81,1.92,3.78,3.95,'C. Seyrek budama','Yüksek maliyetli kenarlar denenir. Silme sonrası grafik bağlı ve köprüsüz kalıyorsa kenar çıkarılır.',RED,15,12)
add_text(s,'Çıktı koşulu: bağlı bileşen sayısı = 1  ve  köprü sayısı = 0',1.1,6.25,11.1,0.35,15,TEAL,True,align=PP_ALIGN.CENTER)
add_text(s,'Not: Uygulanan yöntem sezgiseldir; küresel minimum maliyetli çözüm garantisi vermez.',1.1,6.68,11.1,0.22,9,MUTED,italic=True,align=PP_ALIGN.CENTER)

# Slide 13 lambda2
s=prs.slides.add_slide(blank); set_bg(s); add_title(s,'12  |  Cebirsel bağlantılılık','Laplasyen ve ikinci en küçük özdeğer λ₂','λ₂ tüm ağın bağlantılılık yapısını özetler; köprü kontrolünün yerine geçmez.',13)
add_shape(s,0.76,1.9,5.2,3.95,PANEL,line='263B50')
add_text(s,'L = D − W',1.15,2.25,4.45,0.5,24,WHITE,True,align=PP_ALIGN.CENTER)
add_text(s,'D: derece / ağırlık matrisi\nW: simetrik kenar ağırlığı matrisi\nL: graf Laplasyeni',1.2,3.15,4.35,1.2,14,MUTED,align=PP_ALIGN.CENTER)
add_shape(s,6.35,1.9,6.15,3.95,PANEL,line='263B50')
add_text(s,'0 = λ₁ ≤ λ₂ ≤ … ≤ λₙ',6.72,2.25,5.4,0.5,22,WHITE,True,align=PP_ALIGN.CENTER)
add_text(s,'Bağlı yönsüz graf: λ₂ > 0\nBağlantısız graf: λ₂ = 0',6.8,3.15,5.2,0.85,15,TEAL,True,align=PP_ALIGN.CENTER)
add_text(s,'Daha büyük λ₂ genellikle daha güçlü spektral bağlantılılığa işaret eder.',6.85,4.35,5.15,0.55,11,MUTED,align=PP_ALIGN.CENTER)
add_shape(s,1.1,6.08,11.1,0.52,'25364A',line='25364A')
add_text(s,'Önemli: Köprüsü olan bağlı bir grafın da λ₂ değeri pozitiftir.',1.35,6.21,10.6,0.22,12,GOLD,True,align=PP_ALIGN.CENTER)

# Slide 14 distributed lambda2 caveat
s=prs.slides.add_slide(blank); set_bg(s); add_title(s,'13  |  Dağıtık hesaplama','λ₂ tahmini: yerel güncelleme, komşu uzlaşısı','Her düğüm ortalama ve normalizasyon için Metropolis ağırlıklı komşu mesajlaşması kullanır.',14)
add_card(s,0.8,1.92,3.75,2.1,'Merkezi referans','Küçük/orta boyutlu graf için yoğun Laplasyen matrisi ve simetrik özdeğer çözücüsü.',GOLD,14,12)
add_card(s,4.78,1.92,3.75,2.1,'Metropolis uzlaşısı','Düğümler kendi ve komşularının değerlerini dereceye bağlı ağırlıklarla birleştirir.',TEAL,14,12)
add_card(s,8.76,1.92,3.75,2.1,'Senkron mesaj turları','Ortalama ve kare ortalama tahmini komşu mesajlarıyla hesaplanır; global sum/norm kullanılmaz.',GOLD,14,12)
add_shape(s,0.8,4.42,11.7,1.42,PANEL2,line='2D4A61')
add_text(s,'Kod, Metropolis ağırlıklı senkron komşu mesajlaşmasını tek süreçte simüle eder. Her düğüm yalnızca komşularından gelen durumları kullanır.',1.08,4.68,11.1,0.62,14,WHITE,True,align=PP_ALIGN.CENTER)
add_text(s,'Sınır: Bu bir çoklu makine / radyo dağıtımı değildir; gerçek düğüm süreçleriyle iletişim ve hata toleransı ayrıca doğrulanmalıdır.',1.1,6.18,11.0,0.42,10,TEAL,True,align=PP_ALIGN.CENTER)

# Slide 15 software
s=prs.slides.add_slide(blank); set_bg(s); add_title(s,'14  |  Yazılım mimarisi','Python doğrulama katmanı + C++20 CSR motoru','İki dilin kapsamı şu an aynı değildir; performans karşılaştırmasında bu ayrım korunmalıdır.',15)
add_shape(s,0.78,1.92,5.65,4.38,PANEL,line='263B50')
add_text(s,'PYTHON',1.1,2.18,4.95,0.38,17,TEAL,True,align=PP_ALIGN.CENTER)
add_text(s,'RF parametrelerinden graf üretimi\nRSSI / SNR / başarı olasılığı\nTarjan / Log-Dijkstra\nKruskal / yedek kenar / budama\nYoğun λ₂ + Metropolis uzlaşısı\nİsteğe bağlı CuPy / CUDA λ₂\npytest + RF / deney CSV / JSON',1.32,2.82,4.6,2.75,12,WHITE,align=PP_ALIGN.CENTER)
add_shape(s,6.85,1.92,5.65,4.38,PANEL,line='263B50')
add_text(s,'C++20',7.18,2.18,4.95,0.38,17,GOLD,True,align=PP_ALIGN.CENTER)
add_text(s,'CSR (Compressed Sparse Row)\nCSV kenar listesi yükleyici\nİteratif Tarjan köprü bulma\nLog-Dijkstra en güvenilir yol\nJSON biçiminde CLI çıktısı\nCMake ile derleme\nGitHub Actions derleme testi',7.4,2.82,4.6,2.75,13,WHITE,align=PP_ALIGN.CENTER)
add_text(s,'C++20 kapsamı hâlâ CSR, Tarjan ve Log-Dijkstra ile sınırlı; bu iki algoritmanın Python sonuçları CI içinde karşılaştırılır.',1.2,6.52,11.0,0.28,10,RED,True,align=PP_ALIGN.CENTER)

# Slide 16 experiments
s=prs.slides.add_slide(blank); set_bg(s); add_title(s,'15  |  Deney tasarımı','Ölçüm planı ve CSV kanıtı','Zaman ve bellek sonuçları yalnızca aynı girdi ve açıklanmış donanım koşullarında karşılaştırılmalıdır.',16)
cols=[('B0','Elle izlenebilir küçük graf','Algoritma doğruluğu'),('B1','RF / NLOS senaryosu','Kenar olasılığı ve kopuş'),('B2','Orta ölçekli sentetik ağ','Süre, köprü, bileşen, λ₂'),('B3','Seyrek / yoğun senaryo','Ölçek ve bellek'),('B4','C++20 büyük ölçek','CSR performansı')]
for i,(a,b,c) in enumerate(cols):
    x=0.78+i*2.48
    add_shape(s,x,2.05,2.22,2.5,PANEL,line='263B50')
    add_text(s,a,x+0.1,2.28,2.02,0.42,20,TEAL if i%2==0 else GOLD,True,align=PP_ALIGN.CENTER)
    add_text(s,b,x+0.13,2.92,1.96,0.55,11,WHITE,True,align=PP_ALIGN.CENTER)
    add_text(s,c,x+0.13,3.65,1.96,0.55,9,MUTED,align=PP_ALIGN.CENTER)
add_shape(s,0.85,4.95,11.65,1.15,PANEL2,line='2D4A61')
add_text(s,'CSV alanları',1.12,5.2,1.7,0.3,12,TEAL,True)
add_text(s,'seed · n · m · runtime_ms · bridge_count · component_count · λ₂ · peak_memory',2.85,5.18,9.1,0.37,12,WHITE,True,align=PP_ALIGN.CENTER)
add_text(s,'Tekrarlı koşu + sabit tohum + ortam bilgisi + ortalama / medyan / yayılım',1.05,6.45,11.25,0.28,10,GOLD,True,align=PP_ALIGN.CENTER)

# Slide 17 evidence & tests
s=prs.slides.add_slide(blank); set_bg(s); add_title(s,'16  |  Doğrulama','Testler neyi kanıtlıyor, neyi kanıtlamıyor?','Otomatik test geçmesi, belirtilen örneklerde algoritma davranışını doğrular; saha doğrulaması değildir.',17)
add_card(s,0.82,1.9,5.55,2.05,'Python testleri','Tarjan köprü / çevrim kontrolü\nLog-Dijkstra yol güvenilirliği\nMST ve köprüsüz budama\nDense λ₂ – komşu uzlaşısı karşılaştırması\nRF CSV → çizge entegrasyon testi',GREEN,14,11)
add_card(s,6.72,1.9,5.55,2.05,'C++20 CI','CMake yapılandırma ve derleme\nOrtak CSV üzerinde CLI çalıştırma\nPython / C++ köprü kümesi karşılaştırması\nPython / C++ yol güvenilirliği karşılaştırması\nRF uçtan uca demo',TEAL,14,11)
add_shape(s,0.82,4.35,11.45,1.55,PANEL2,line='2D4A61')
add_text(s,'GitHub Actions son algoritma güncellemesinde',1.12,4.65,5.15,0.32,14,WHITE,True)
add_text(s,'Python pytest: başarılı',6.6,4.59,2.35,0.38,13,GREEN,True,align=PP_ALIGN.CENTER)
add_text(s,'C++ parity testi',9.0,4.59,2.8,0.38,13,GREEN,True,align=PP_ALIGN.CENTER)
add_text(s,'Yeni yerel donanım ölçümleri ve gerçek RF saha verisi ayrıca üretilmelidir.',1.25,5.35,10.5,0.3,10,MUTED,italic=True,align=PP_ALIGN.CENTER)

# Slide 18 limits
s=prs.slides.add_slide(blank); set_bg(s); add_title(s,'17  |  Sınırlılıklar','Mevcut sürümün açık sınırları','Akademik savunmada uygulanmış özelliklerle gelecekteki geliştirmeleri birbirinden ayırıyorum.',18)
add_card(s,0.82,1.9,5.55,1.55,'RF kalibrasyonu','Lojistik p(SNR) eğrisi senaryodur; gerçek modem ölçümüyle kalibre edilmelidir.',GOLD,14,11)
add_card(s,6.72,1.9,5.55,1.55,'Dağıtık λ₂','Metropolis komşu uzlaşısı simülatörü var; çoklu makine dağıtımı henüz yok.',RED,14,11)
add_card(s,0.82,3.72,5.55,1.55,'C++ kapsamı','C++20 motoru şu an Tarjan ve Log-Dijkstra işlevlerini kapsar.',TEAL,14,11)
add_card(s,6.72,3.72,5.55,1.55,'Ölçek kanıtı','Büyük ölçek ve GPU benchmark sonuçları bu kaynak kodla henüz doğrulanmış değildir.',GOLD,14,11)
add_text(s,'Sonraki adımlar: RF kalibrasyonu · çoklu süreç / cihaz λ₂ dağıtımı · C++ kapsamını genişletmek · GPU benchmark · gerçek saha verisi',1.0,5.82,11.25,0.66,11,TEAL,True,align=PP_ALIGN.CENTER)

# Slide 19 conclusion
s=prs.slides.add_slide(blank); set_bg(s)
add_text(s,'SONUÇ',0.8,0.75,3.0,0.28,10,TEAL,True)
add_text(s,'Bağlantı dayanıklılığı,\nölçülebilir bir algoritma problemidir.',0.8,1.38,11.1,1.25,30,WHITE,True)
add_shape(s,0.82,3.15,11.65,1.38,PANEL,line='2B4258')
add_text(s,'RF → p → G(V,E) → Tarjan / Log-Dijkstra → MKA + budama → λ₂ → CSV kanıtı',1.1,3.58,11.05,0.45,17,TEAL,True,align=PP_ALIGN.CENTER)
add_text(s,'Ana mesaj',0.95,5.08,1.55,0.25,10,GOLD,True)
add_text(s,'Bir ağın bağlı olması yeterli değildir. Tek bağlantı arızasından sonra da bağlı kalabilmesi, yedek bağlantıların doğru seçilmesi ve bu davranışın deneyle gösterilmesi gerekir.',2.55,4.95,9.25,0.9,15,WHITE,True)
add_text(s,'Teşekkür ederim. Sorularınızı yanıtlayabilirim.',0.9,6.58,11.3,0.32,14,MUTED,align=PP_ALIGN.CENTER)
add_text(s,'BLM602  •  P13',0.9,7.15,2.0,0.18,8,MUTED)

prs.save(PPT_PATH)

# SPEECH SCRIPT CONTENT
slides = [
("1. Kapak ve proje başlığı", "0:40", "Merhaba. Ben Haluk Can Sarıöz. Bu sunumda BLM602 dönem projem olan Kablosuz Ağlarda Bağlantı Dayanıklılığı konusunu anlatacağım. Projenin temelinde COST231 tabanlı RF yol kaybı modellemesi, görüş hattı dışı yani NLOS koşullarının benzetimi, grafik üzerinde kritik bağlantıların belirlenmesi ve tek kenar arızasına karşı yedekli bir topoloji oluşturulması bulunuyor. Bu amaçla Tarjan, Log-Dijkstra, Kruskal tabanlı minimum kapsayan ağaç yaklaşımı ve cebirsel bağlantılılık ölçüsü olan lambda iki birlikte ele alınıyor. Sunum boyunca yalnızca algoritmaların ne yaptığını değil, aralarındaki veri akışını, kullandığım matematiksel dönüşümleri, yazılım uygulamasını ve şu anki sınırlılıkları da açıklayacağım."),
("2. Problem ve motivasyon", "1:00", "Kablosuz ağlarda bir düğümün diğer düğümlerle haberleşebilmesi, yalnızca sinyalin başlangıçta yeterince güçlü olmasına bağlı değildir. İletişim ortamı zamanla değişebilir. Betonarme duvarlar, bina geometrisi, mesafe, girişim ve gölgelenme bir bağlantının kalitesini düşürebilir. Bazı ağlarda iki bölge arasındaki tek bağlantı zayıfladığında veya koptuğunda ağ iki ayrı parçaya bölünebilir. Böyle bir bağlantı çizge teorisinde köprü kenar olarak adlandırılır. Bu proje şu soruya odaklanıyor: RF koşulları kötüleştiğinde hangi bağlantıların kritik hâle geldiğini belirleyebilir miyiz? Ardından, mevcut bağlantı adayları arasından yedek yollar seçerek ağın tek bir kenar arızasına karşı bağlı kalmasını sağlayabilir miyiz? Buradaki hedef yalnızca kapsama alanını artırmak değil, ağın topolojik dayanıklılığını sayısal olarak ölçmek ve iyileştirmektir."),
("3. Amaç ve kapsam", "0:55", "Proje dört aşamadan oluşuyor. İlk aşamada kablosuz ağ bir çizge olarak modelleniyor. Düğümler sensörleri, yönlendiricileri veya erişim noktalarını; kenarlar ise aralarında kurulabilen bağlantıları temsil ediyor. Her kenara bir başarı olasılığı atanıyor. İkinci aşamada COST231-Hata ile açık alan yol kaybı tahmin ediliyor ve duvarlardan kaynaklanan ek kayıplar senaryo olarak uygulanıyor. Böylece NLOS etkisi kenar güvenilirliğini düşürebiliyor. Üçüncü aşamada Tarjan ile köprüler bulunuyor, Kruskal ile başlangıç omurgası oluşturuluyor ve yedek bağlantılar ekleniyor. Daha sonra gereksiz kenarlar, iki-kenar bağlılık özelliği korunarak budanıyor. Son aşamada lambda iki ve diğer deney metrikleri ölçülüyor. Bu aşamaların her biri Python ve C++20 altyapısı içinde farklı kapsamlarla uygulanıyor."),
("4. Uçtan uca sistem akışı", "0:50", "Bu slayt projenin genel veri akışını gösteriyor. İlk olarak frekans, mesafe, anten yükseklikleri ve duvar kayıpları gibi RF parametreleri alınıyor. Bu parametrelerden yol kaybı ve alınan sinyal seviyesi hesaplanıyor. Sinyal-gürültü oranı daha sonra bir bağlantı başarı olasılığına dönüştürülüyor. Elde edilen olasılıklarla G eşittir V ve E çizgesi kuruluyor. Grafik algoritmaları bu çizge üzerinde kritik kenarları, güvenilir yolları ve yedek bağlantıları belirliyor. Son aşamada köprü sayısı, bileşen sayısı, lambda iki, çalışma süresi ve bellek kullanımı gibi ölçüler kaydediliyor. Böylece RF katmanında yapılan bir değişikliğin grafik katmanında ne tür bir sonuç ürettiği adım adım izlenebiliyor."),
("5. Çizge modeli", "0:55", "Grafik modelimiz yönsüz ve basit bir çizgedir. V kümesi düğümleri, E kümesi kenarları gösterir. Her kenarda ayrıca p ile gösterdiğimiz bir başarı olasılığı bulunur. Örneğin p değeri sıfır virgül doksan beş ise, model varsayımlarımız altında bu bağlantının iletim başarısı yüzde doksan beş olarak temsil edilir. Bu olasılıklar bağımsız bağlantı başarıları kabul edilerek yol güvenilirliğini hesaplamakta kullanılır. Mevcut kodda öz-döngü ve paralel kenar desteklenmiyor. Bu bir model sınırıdır; gerçek bir kablosuz ağda birden fazla kanal veya arayüz aynı düğüm çifti arasında paralel bağlantılar oluşturabilir. Böyle bir senaryoya geçilecekse veri modeli ve Tarjan uygulaması çoklu kenar kimliklerini daha geniş şekilde ele almalıdır. Mevcut sürümde her kenar benzersiz bir düğüm çifti olarak tutuluyor."),
("6. COST231-Hata ve NLOS", "1:20", "RF modellemesinde kullandığım temel formül COST231-Hata yol kaybı denklemidir. Denklemde f taşıyıcı frekansını megahertz cinsinden, d baz istasyonu ile mobil istasyon arasındaki mesafeyi kilometre cinsinden, h b baz istasyonu anten yüksekliğini, h m ise mobil anten yüksekliğini metre cinsinden ifade eder. a parantez h m terimi mobil anten yüksekliği düzeltmesidir. C m terimi ise kentsel ortam için ek düzeltme katsayısıdır; bu uygulamada büyükşehir kabulünde üç desibel, diğer durumda sıfır desibel kullanılır. COST231-Hata makro hücresel açık alan modeli olduğu için kodda nominal parametre aralıkları kontrol ediliyor: frekans 1500 ile 2000 megahertz, mesafe 1 ile 20 kilometre aralığında. NLOS etkisi için duvar kayıplarını ayrı bir terim olarak ekliyorum. Yani toplam kayıp, COST231-Hata yol kaybına seçilen duvar kayıplarının toplamının eklenmesiyle bulunuyor. Burada önemli bir sınır var: Bu yaklaşım tam COST231 Multi-Wall ya da Walfisch-Ikegami modeli değildir. Açık alan modeline eklenmiş, açıkça tanımlanmış bir duvar kaybı senaryosudur."),
("7. Link bütçesi ve başarı olasılığı", "1:10", "Yol kaybı tek başına çizgeye doğrudan kenar ağırlığı olarak aktarılmıyor. Önce link bütçesi kuruyorum. RSSI yani alınan sinyal gücü; verici gücü ve anten kazançlarının toplamından yol kaybı ile duvar kaybının çıkarılmasıyla hesaplanıyor. SNR ise RSSI değerinden gürültü tabanının çıkarılmasıyla bulunuyor. Bu SNR değerini başarı olasılığına dönüştürmek için lojistik bir fonksiyon kullanılıyor. Formülde z, gerekli SNR eşiği gama ile gerçek SNR arasındaki farkın geçiş genişliği s değerine bölünmesidir. z pozitif ve büyük olduğunda olasılık bire yaklaşır; z negatif ve büyük olduğunda sıfıra yaklaşır. Geçiş genişliği, eşik çevresinde olasılığın ne kadar hızlı değiştiğini belirler. Bu fonksiyon bir benzetim varsayımıdır. Belirli bir modem için ölçülmüş paket hata oranı eğrisi değildir. Gerçek donanım iddiası için saha ölçümleriyle kalibrasyon gerekir."),
("8. NLOS arıza enjeksiyonu", "0:55", "Arıza enjeksiyonunda seçilen kenarlara ek desibel kaybı tanımlıyorum. Duvar sayısı veya malzemesi gibi senaryo parametreleri bu ek kayba dönüştürülebilir. Ek kayıp arttıkça bağlantının başarı olasılığı düşüyor. Kullanıcı tarafından belirlenen bir eşik değerin altına inen kenarlar grafikten kaldırılabiliyor. Böylece aynı başlangıç ağı üzerinde normal durum ve NLOS arıza durumu karşılaştırılabiliyor. Buradaki önemli nokta, arızanın yalnızca bir görsel değişiklik olmamasıdır. Kenarın çıkarılmasıyla köprü sayısı, bağlı bileşen sayısı ve kaynak-hedef arasındaki alternatif yol varlığı değişebilir. Bu nedenle sonraki algoritmalar, RF katmanında yapılan müdahalenin topolojik etkisini ölçmek için çalıştırılıyor."),
("9. Tarjan algoritması", "1:10", "Tarjan algoritmasını çizgedeki köprü kenarları bulmak için kullanıyorum. Algoritma derinlik öncelikli arama, yani DFS üzerinde çalışır. Her düğüm ilk ziyaret edildiğinde disc değeri atanır. Bu değer düğümün keşfedilme sırasını gösterir. low değeri ise düğümün DFS alt ağacından, ağaç kenarları ve geri kenarlar kullanılarak ulaşılabilen en küçük keşif zamanını tutar. u düğümünden v düğümüne bir DFS ağaç kenarı varsa ve v'nin alt ağacından u'nun keşif zamanından daha eski bir düğüme ulaşmak mümkün değilse, yani low[v] disc[u] değerinden büyükse, u ile v arasındaki kenar köprüdür. Bunun sebebi o kenar kaldırıldığında alt ağaç ile grafın geri kalanı arasında başka bir yol bulunmamasıdır. Kodda DFS iteratif biçimde uygulanmıştır. Bu sayede çok derin çizgelerde özyineleme derinliği sınırı riski azaltılır. Algoritmanın zaman karmaşıklığı O(V artı E)'dir; her düğüm ve kenar sabit sayıda işlenir."),
("10. Log-Dijkstra", "1:15", "Dijkstra algoritması normalde negatif olmayan kenar maliyetleriyle en kısa yolu bulur. Bizim problemimizde ise kenarlar mesafe değil, bağlantı başarı olasılığı taşır. Bir yolun başarılı olma olasılığını, yol üzerindeki kenarların bağımsız olduğu varsayımıyla bu olasılıkların çarpımı olarak hesaplıyoruz. Örneğin iki bağlantı da sıfır virgül doksan güvenilir ise yolun güvenilirliği sıfır virgül doksan çarpı sıfır virgül doksan, yani sıfır virgül seksen bir olur. Çarpımlarla optimizasyon yapmak yerine her kenara w eşittir eksi logaritma p maliyeti veriyorum. Logaritma çarpımı toplama dönüştürür. Dolayısıyla yol maliyetlerinin toplamını küçültmek, yol başarı olasılıklarının çarpımını büyütmekle eşdeğerdir. p değeri sıfır ile bir arasında olduğundan eksi logaritma p negatif olmayan bir sayıdır. Bu da Dijkstra'nın temel koşulunu sağlar. İkili yığın ile karmaşıklık O((V+E) log V) olarak ifade edilir. Sıfır olasılıklı bağlantı modelde kullanılabilir kenar olarak tutulmaz."),
("11. MST neden yeterli değil?", "1:00", "Burada projenin kritik algoritmik noktalarından biri var. Kruskal algoritması Minimum Spanning Tree, yani minimum kapsayan ağaç üretir. Bağlı ve V düğümlü bir çizgede bu ağaç tam olarak V eksi bir kenar içerir. Fakat bir ağaçta her kenar köprüdür. Çünkü ağaçta iki düğüm arasında tek bir basit yol vardır. Bu yoldaki bir kenar kaldırılırsa ağaç iki parçaya ayrılır. Dolayısıyla önce MST oluşturup sonra bütün köprüleri silmek doğru bir çözüm değildir; ağın bağlantısı kaybolur. Bu nedenle MST'yi nihai dayanıklı ağ olarak değil, düşük maliyetli başlangıç omurgası olarak kullanıyorum. Yedek bağlantılar, orijinal grafın MST dışında kalan kenarları arasından seçilmelidir. Böylece bağlantı maliyetini düşük tutarken tek kenar arızasına karşı alternatif yol oluşturulabilir."),
("12. Yedek bağlantı ekleme ve budama", "1:15", "Uygulamada önce Kruskal ile başlangıç omurgası kuruluyor. Daha sonra Tarjan çalıştırılarak köprüler belirleniyor. Her köprü kaldırıldığında grafın iki tarafında kalan düğüm kümeleri düşünülüyor. Orijinal graf içinde bu iki tarafı birbirine bağlayan, henüz seçilmemiş kenarlar yedek adaylardır. Kod, bu adaylar arasında maliyeti en düşük olanı ekliyor ve köprü kontrolünü yeniden yapıyor. Yeterli aday kenar kalmadığında algoritma başarısızlık durumunu da raporlayabiliyor. Yedek bağlantılar eklendikten sonra seyrek budama uygulanıyor. Bu aşamada yüksek maliyetli kenarlar sırayla çıkarılmayı deniyor. Bir kenar kaldırıldığında grafik hâlâ tek bileşenli ve köprüsüz kalıyorsa kenar siliniyor. Aksi durumda kenar korunuyor. Son koşul, bağlı bileşen sayısının bir ve köprü sayısının sıfır olmasıdır. Bu yöntem açıklanabilir bir sezgiseldir; küresel optimum minimum maliyetli çözümü garanti etmez."),
("13. Laplasyen ve lambda iki", "1:20", "Grafın genel bağlantılılık yapısını spektral olarak değerlendirmek için Laplasyen matrisini kullanıyorum. L eşittir D eksi W. D, düğümlerin ağırlıklı derecelerini içeren köşegen matristir. W ise kenar ağırlıklarını içeren simetrik komşuluk matrisidir. Bu projede kenar başarı olasılığı ağırlıklı Laplasyen için iletkenlik benzeri ağırlık olarak kullanılır. Laplasyen simetrik olduğu için özdeğerleri gerçektir ve sıralandığında birinci özdeğer sıfırdır. İkinci en küçük özdeğer lambda iki, cebirsel bağlantılılık olarak adlandırılır. Yönsüz bir graf bağlantılı ise lambda iki pozitiftir; bağlantısız ise sıfırdır. Lambda iki büyüdükçe ağın spektral bağlantılılığı genellikle artar. Ancak bu ölçü ile köprü kavramını karıştırmamak gerekir. Köprüye sahip bir bağlı çizgenin de lambda iki değeri sıfırdan büyük olabilir. Bu nedenle Tarjan ile köprü kontrolü ve lambda iki ölçümü birbirini tamamlar; aynı özelliği ölçmezler."),
("14. Dağıtık lambda iki yaklaşımı", "1:10", "Dağıtık hesaplama kısmında önce yoğun Laplasyen matrisinden elde edilen lambda iki değerini referans kabul ediyorum. İkinci yöntemde her düğüm, kendi vektör bileşeni ve doğrudan komşularından aldığı değerlerle Laplasyen-vektör çarpımını hesaplıyor. Ortalama çıkarma ve normalizasyon için merkezi bir toplam ya da norm çağrısı kullanmak yerine Metropolis ağırlıklı ortalama uzlaşısı uygulanıyor. Her turda düğüm kendi durumunu ve komşularının son durumunu, düğüm derecelerine bağlı ağırlıklarla birleştiriyor. Böylece değerler ağ üzerinde komşudan komşuya yayılıyor ve uzlaşı değerine yaklaşıyor. Karelerin ortalaması üzerinden ölçekleme yapılıyor; Rayleigh oranı da aynı komşu uzlaşısıyla tahmin ediliyor. Kodda mesajlaşma turları ayrıca sayılıyor. Burada önemli sınır şudur: algoritma gerçek bir eşler-arası güncelleme protokolünü tek süreçte simüle ediyor. Henüz ayrı bilgisayarlarda çalışan düğümler, ağ üzerinden gerçek mesaj iletimi veya düğüm arızası altında uzlaşı testleri yapılmış değil. Dolayısıyla bunu dağıtık protokol simülatörü olarak ifade ediyorum, saha ortamında dağıtık sistem kurulmuş gibi sunmuyorum."),
("15. Yazılım mimarisi", "1:00", "Python tarafında artık RF parametrelerinden doğrudan çizge üreten ayrı bir işlem hattı bulunuyor. CSV dosyasından frekans, mesafe, anten yüksekliği, verici gücü ve duvar kayıpları okunuyor. COST231-Hata ile yol kaybı, link bütçesiyle RSSI ve SNR, lojistik senaryo eğrisiyle de başarı olasılığı hesaplanıyor. Eşik altındaki kenarlar elenerek ağırlıklı çizge oluşturuluyor. Bu çizge üzerinde Tarjan, Log-Dijkstra, Kruskal tabanlı yedek ekleme, köprüsüz budama ve lambda iki çalıştırılıyor. Lambda iki tarafında yoğun referans ve Metropolis uzlaşısı simülatörü var. CUDA destekli makinede isteğe bağlı CuPy lambda iki fonksiyonu da çağrılabiliyor. C++20 tarafında CSR veri yapısı, Tarjan ve Log-Dijkstra bulunuyor. CI, ortak CSV üzerinde Python ve C++ köprü kümeleri ile yol güvenilirliğini karşılaştırıyor. Ancak C++ sürümünün tüm Python işlevlerini kapsamadığını özellikle belirtmek gerekir."),
("16. Deney tasarımı ve CSV", "1:00", "Deneylerin tekrarlanabilir olması için her koşuda sabit bir tohum, düğüm sayısı, kenar sayısı ve yazılım ortamı kaydediliyor. Küçük örneklerde algoritma doğruluğu elle takip edilebilecek şekilde kontrol ediliyor. RF senaryosunda normal durumla NLOS sonrası durum karşılaştırılıyor. Orta ve büyük ölçekli çizgelerde Tarjan süresi, Dijkstra süresi, budama süresi, köprü sayısı, bileşen sayısı ve lambda iki ölçülüyor. CSV çıktısında ayrıca Python sürümü, platform bilgisi ve tracemalloc ile izlenen Python bellek tahsisi bulunuyor. Bu son ölçüm, işletim sisteminin process peak RSS değerine eşit değildir; bu ayrım raporda korunmalıdır. Sağlıklı bir performans raporu için ölçümler birden çok kez çalıştırılmalı, ortalama ve medyan yanında standart sapma veya benzeri yayılım ölçüsü verilmelidir. Şu anki örnek topoloji sentetiktir; gerçek RF saha ölçümü olarak sunulmamalıdır."),
("17. Testler ve doğrulama", "1:00", "Testlerde Tarjan'ın yol grafında bütün kenarları köprü bulması, çevrim grafında ise köprü bulmaması kontrol ediliyor. Log-Dijkstra'nın seçtiği yolun güvenilirliği beklenen olasılık çarpımıyla karşılaştırılıyor. MST, yedek kenar ekleme ve budama aşamalarında köprüsüzlük koşulu denetleniyor. Lambda iki için yoğun özdeğer referansı ile Metropolis komşu uzlaşısı tahmini belirli bir toleransla karşılaştırılıyor. RF entegrasyon testleri, CSV içinden link bütçesi hesaplanmasını, duvar kaybının olasılığı düşürmesini ve tekrar eden kenarların reddedilmesini kontrol ediyor. C++ CI işinde aynı CSV Python ve C++ motorlarına veriliyor; köprü kümeleri, en güvenilir yol ve yol olasılığı karşılaştırılıyor. Ayrıca GitHub Actions RF uçtan uca demo komutunu çalıştırıyor. Bu testlerin anlamı, belirlenen sentetik girdilerde yazılım davranışını doğrulamaktır. Gerçek modem performansı veya gerçek saha dayanıklılığı bu testlerle kanıtlanmış olmaz."),
("18. Sınırlılıklar ve gelecek çalışma", "0:55", "Mevcut sürümün bazı sınırlarını özellikle belirtmek istiyorum. İlk olarak COST231-Hata açık alan makro hücre modelidir; duvar kaybı ayrı bir senaryo terimi olarak eklenmiştir. Tam COST231 Multi-Wall veya Walfisch-Ikegami modeli henüz uygulanmış değildir. İkinci olarak lojistik başarı olasılığı varsayımsal bir eşleme fonksiyonudur ve modem ölçümleriyle kalibre edilmelidir. Üçüncü olarak lambda iki algoritmasında Metropolis ağırlıklı komşu uzlaşısı vardır; fakat bu, tek süreçte çalışan bir simülatördür ve gerçek çoklu makine dağıtımı değildir. Dördüncü olarak C++ motorunda şu an Tarjan ve Log-Dijkstra vardır; RF ve lambda iki katmanı Python tarafındadır. İsteğe bağlı CuPy ve CUDA destekli lambda iki kodu eklenmiştir; ancak hedef GPU donanımında benchmark alınmadığı için hızlanma iddiası yapılmamaktadır. Bundan sonraki işlerim, RF model varyantını ders tanımına göre netleştirmek, C++ ve Python arasında parity testleri eklemek, dağıtık uzlaşı temelli lambda iki algoritmasını geliştirmek ve sabit tohumlu büyük ölçek deneyleri üretmektir."),
("19. Sonuç", "0:40", "Sonuç olarak bu projede RF ortamından gelen bağlantı güvenilirliği bilgisini grafik algoritmalarına aktaran bir işlem hattı kurdum. COST231-Hata ve duvar kaybı senaryosu RF tarafında yol kaybını temsil ediyor. Bu kayıplar başarı olasılığına çevriliyor. Log-Dijkstra bu olasılıkları toplamsal maliyete dönüştürerek en güvenilir yolu buluyor. Tarjan kritik köprüleri ortaya çıkarıyor. Kruskal başlangıç omurgasını kuruyor; yedek kenar ekleme ve köprüsüz budama ise tek kenar arızasına karşı topolojiyi güçlendirmeyi hedefliyor. Lambda iki, ağın spektral bağlantılılığını ayrıca ölçüyor. En önemli çıkarımım şu: Bir ağın bağlı olması tek başına yeterli değildir. Tek bir bağlantı arızasından sonra da bağlı kalabilmesi, yedek bağlantıların doğru seçilmesi ve bu davranışın tekrarlanabilir deneylerle gösterilmesi gerekir. Teşekkür ederim. Sorularınızı yanıtlayabilirim.")
]

# Build DOCX

doc = Document()
sec = doc.sections[0]
sec.top_margin = DInches(0.58); sec.bottom_margin = DInches(0.52)
sec.left_margin = DInches(0.85); sec.right_margin = DInches(0.8)
sec.header_distance = DInches(0.3); sec.footer_distance = DInches(0.3)

styles = doc.styles
styles['Normal'].font.name = 'Calibri'; styles['Normal']._element.rPr.rFonts.set(qn('w:eastAsia'),'Calibri')
styles['Normal'].font.size = DPt(10.5); styles['Normal'].font.color.rgb = DRGB(39,53,68)
styles['Normal'].paragraph_format.space_after = DPt(6)
for stname,size,color in [('Title',27,(11,23,38)),('Heading 1',17,(18,85,105)),('Heading 2',12,(26,115,122))]:
    st=styles[stname]; st.font.name='Calibri'; st._element.rPr.rFonts.set(qn('w:eastAsia'),'Calibri')
    st.font.size=DPt(size); st.font.bold=True; st.font.color.rgb=DRGB(*color)

# Header / footer
header=sec.header.paragraphs[0]
header.text='BLM602  |  P13 DÖNEM PROJESİ'
header.alignment=WD_ALIGN_PARAGRAPH.RIGHT
for r in header.runs:
    r.font.name='Calibri'; r.font.size=DPt(8); r.font.bold=True; r.font.color.rgb=DRGB(37,158,155)
footer=sec.footer.paragraphs[0]
footer.alignment=WD_ALIGN_PARAGRAPH.CENTER
fr=footer.add_run('Kablosuz Ağlarda Bağlantı Dayanıklılığı  •  Haluk Can Sarıöz  •  ')
fr.font.size=DPt(8); fr.font.color.rgb=DRGB(100,115,130)
# page number field
fld=OxmlElement('w:fldSimple'); fld.set(qn('w:instr'),'PAGE'); footer._p.append(fld)

# cover page
p=doc.add_paragraph(); p.alignment=WD_ALIGN_PARAGRAPH.CENTER; p.paragraph_format.space_before=DPt(60)
r=p.add_run('BLM602  |  2026–2027 GÜZ'); r.bold=True; r.font.size=DPt(11); r.font.color.rgb=DRGB(37,158,155)
p=doc.add_paragraph(); p.alignment=WD_ALIGN_PARAGRAPH.CENTER; p.paragraph_format.space_before=DPt(32)
r=p.add_run('KABLOSUZ AĞLARDA\nBAĞLANTI DAYANIKLILIĞI'); r.bold=True; r.font.size=DPt(26); r.font.color.rgb=DRGB(11,23,38)
p=doc.add_paragraph(); p.alignment=WD_ALIGN_PARAGRAPH.CENTER; p.paragraph_format.space_before=DPt(15)
r=p.add_run('COST231 / NLOS RF arıza enjeksiyonu, seyrek budama ve dağıtık cebirsel bağlantılılık (λ₂)'); r.font.size=DPt(13); r.font.color.rgb=DRGB(85,102,120)
p=doc.add_paragraph(); p.alignment=WD_ALIGN_PARAGRAPH.CENTER; p.paragraph_format.space_before=DPt(44)
r=p.add_run('KONUŞMA METNİ'); r.bold=True; r.font.size=DPt(15); r.font.color.rgb=DRGB(37,158,155)
p=doc.add_paragraph(); p.alignment=WD_ALIGN_PARAGRAPH.CENTER
r=p.add_run('Hazırlayan: Haluk Can Sarıöz\nTahmini sunum süresi: 17–19 dakika'); r.font.size=DPt(11)
p=doc.add_paragraph(); p.alignment=WD_ALIGN_PARAGRAPH.CENTER; p.paragraph_format.space_before=DPt(80)
r=p.add_run('Bu metin, sunumdaki slayt sırasını izleyen okunabilir bir savunma konuşmasıdır.'); r.italic=True; r.font.size=DPt(9); r.font.color.rgb=DRGB(110,125,140)
doc.add_page_break()

# Intro reading guidance
h=doc.add_heading('Kullanım notu', level=1)
p=doc.add_paragraph('Metin slayt slayt düzenlenmiştir. Süreler yaklaşık konuşma süreleridir; teknik terimleri kendi anlatım hızınıza göre vurgulayabilirsiniz. Formüller okunurken sembollerin anlamını açıklayan cümleler metne dahil edilmiştir. Kaynakça bölümü konuşma metnine eklenmemiştir.')
# compact agenda table
h=doc.add_heading('Sunum akışı', level=2)
t=doc.add_table(rows=1, cols=2); t.alignment=WD_TABLE_ALIGNMENT.CENTER; t.style='Light Shading Accent 1'
t.rows[0].cells[0].text='Bölüm'; t.rows[0].cells[1].text='İçerik'
for a,b in [('Problem ve yaklaşım','Motivasyon, kapsam, sistem akışı'),('Model ve algoritmalar','Çizge, RF/NLOS, Tarjan, Log-Dijkstra, MKA, budama'),('Bağlantılılık ve uygulama','Laplasyen, λ₂, Python/C++20 mimarisi'),('Kanıt ve değerlendirme','Deneyler, testler, sınırlılıklar ve sonuç')]:
    cells=t.add_row().cells; cells[0].text=a; cells[1].text=b
for row in t.rows:
    for cell in row.cells:
        cell.vertical_alignment=WD_CELL_VERTICAL_ALIGNMENT.CENTER
        for p0 in cell.paragraphs:
            for rr in p0.runs:
                rr.font.size=DPt(9)

for i,(title,duration,body) in enumerate(slides,1):
    clean_title = title.split('. ', 1)[1] if title[:1].isdigit() and '. ' in title else title
    doc.add_heading(f'Slayt {i}: {clean_title}', level=1)
    p=doc.add_paragraph()
    p.paragraph_format.space_after=DPt(4)
    rr=p.add_run(f'Tahmini süre: {duration}')
    rr.bold=True; rr.font.size=DPt(9); rr.font.color.rgb=DRGB(37,158,155)
    p=doc.add_paragraph(body)
    p.paragraph_format.line_spacing=1.05
    p.paragraph_format.space_after=DPt(6)
    # subtle separator
    p=doc.add_paragraph('')
    p.paragraph_format.space_after=DPt(1)
    pPr=p._p.get_or_add_pPr(); borders=OxmlElement('w:pBdr'); bottom=OxmlElement('w:bottom')
    bottom.set(qn('w:val'),'single'); bottom.set(qn('w:sz'),'3'); bottom.set(qn('w:space'),'1'); bottom.set(qn('w:color'),'DCE5EC')
    borders.append(bottom); pPr.append(borders)

doc.add_heading('Savunma öncesi kısa hatırlatma', level=1)
for item in [
    'COST231-Hata açık alan makro hücresel yol kaybı modelidir; duvar kaybı bu projede ayrıca eklenen senaryo terimidir.',
    'MST tek başına 2-kenar bağlı değildir. Ağaçtaki her kenar köprüdür; yedek kenar eklenmelidir.',
    'λ₂ > 0 bağlantılılığı gösterir; köprü olmadığını tek başına kanıtlamaz.',
    'Mevcut λ₂ tahmini Metropolis ağırlıklı komşu uzlaşısını tek süreçte simüle eder; gerçek çoklu cihaz dağıtımı henüz denenmemiştir.',
    'Python katmanı C++20 motorundan daha geniştir. C++20 şu an CSR, Tarjan ve Log-Dijkstra kapsamındadır.',
    'İsteğe bağlı CuPy / CUDA λ₂ kodu eklidir; ancak hedef GPU üzerinde benchmark alınmadan hızlanma iddiası kurulamaz.',
    'Sentetik demo sonuçlarını gerçek saha ölçümü gibi sunmayın. Donanım, tohum, tekrar sayısı ve ortam bilgisini belirtin.'
]:
    p=doc.add_paragraph(style='List Bullet'); p.paragraph_format.space_after=DPt(0); p.paragraph_format.line_spacing=1.0; rr=p.add_run(item); rr.font.size=DPt(8.7)

doc.save(DOC_PATH)
print(PPT_PATH)
print(DOC_PATH)
print('slides',len(prs.slides),'speech_sections',len(slides))