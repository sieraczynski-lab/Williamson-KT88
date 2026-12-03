"""Plytki frontu Williamson KT88 (dwie wersje do porownania ceny w JLCPCB):

  esp_wyswietlaczy  60 x 44 mm  - gniazdo Waveshare ESP32-S3-Zero (ESP wyswietlaczy) + zlacza: 2 ekrany, VU, lacze ze
                                  sterowaniem, zasilanie 5 V. Enkodery, przycisk i IR na przewodach (jak dotad).
  front_williamson 230 x 40 mm  - to samo + oba enkodery przylutowane do plytki (osie przez sciane przednia),
                                  przejscie do sterowania J9 / J7, zlacze enkodera selektora, przycisku i odbiornika IR.

Plytki stoja pionowo za aluminiowa sciana przednia (widok od strony wnetrza = strona GORA).
Uklad pinow ESP32-S3-Zero wg Waveshare (2 x 9, rozstaw 15,24), enkoder wg KiCad RotaryEncoder_Alps_EC11E-Switch (PEC11R zgodny).
Uruchom:  python3 front_pcb.py   -> ../../pcb/esp_wyswietlaczy/ i ../../pcb/front/
"""
import os, sys
D = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, D)
from pcbgen import Board, F, S3ZERO_PINS
from schwired import WiredSch
from zasilacz_pcb import export

HV = set()
# otwory montazowe dlugiej plytki (x, y w widoku GORA = od wnetrza); te same w obudowie: narzedzia/obudowa/model.py FB_MH_PCB
MH_LONG = [(4.2, 4.2), (60.0, 4.2), (170.0, 4.2), (225.8, 4.2), (29.5, 35.8), (96.0, 35.8), (134.0, 35.8), (202.0, 35.8)]
# (stary modul LOLIN S3 Mini - footprint S3MINI zostaje w pcbgen)
S3_NETS = {"EN": "EN", "IO2": "VU_R", "IO12": "SCK", "IO11": "MOSI", "IO10": "DC", "3V3": "3V3",
           "IO1": "VU_L", "IO6": "BL_G", "IO7": "LCD_RST", "IO8": "CS_R", "IO9": "CS_L",
           "GND": "GND", "IO43": "S3_TX", "IO44": "S3_RX", "VBUS": "+5V"}


# Waveshare ESP32-S3-Zero: te same GPIO co w docs/10 2.3 (wszystkie na listwach)
S3Z_NETS = {"TX": "S3_TX", "RX": "S3_RX", "IO12": "SCK", "IO11": "MOSI", "IO10": "DC", "IO9": "CS_L", "IO8": "CS_R",
            "IO7": "LCD_RST", "IO6": "BL_G", "IO1": "VU_L", "IO2": "VU_R", "3V3": "3V3", "GND": "GND", "5V": "+5V"}


def s3_nets():
    return {str(i + 1): S3Z_NETS[nm] for i, nm in enumerate(S3ZERO_PINS) if nm in S3Z_NETS}


def common(g_e, g_c):
    """Czesc wspolna obu plytek: ESP32-S3-Zero, ekrany, VU, lacze, zasilanie."""
    lcd = lambda cs: ["GND", "3V3", "SCK", "MOSI", "LCD_RST", "DC", cs, "BL"]
    return [
        ("U1", "ESP32-S3-Zero", "ESP32_S3_ZERO", s3_nets(), g_e,
         "Waveshare ESP32-S3-Zero na 2 listwach zenskich 1x9 (rozstaw 15,24); USB-C w dol (pierwsze wgranie programu); GPIO0 i RESET tylko na przyciskach modulu -> przewody do J6 BOOT i J12 EN"),
        ("J1", "LCD_L", "CONN_8", lcd("CS_L"), g_c, "ekran lewy (VU L): 1 GND, 2 VCC 3,3 V, 3 SCL/SCK, 4 SDA/MOSI, 5 RES, 6 DC, 7 CS, 8 BLK; przewod do 10-pinowego modulu wg jego opisu"),
        ("J2", "LCD_R", "CONN_8", lcd("CS_R"), g_c, "ekran prawy (VU P), jak J1"),
        ("J3", "VU", "CONN_4", ["3V3", "GND", "VU_L", "VU_R"], g_c,
         "z plytki glosnikow J8 (ta sama kolejnosc): 1 3V3, 2 GND, 3 VU_L -> GPIO1, 4 VU_R -> GPIO2; ekran przewodu do GND tylko tutaj"),
        ("J4", "LACZE", "CONN_5", ["GND", "S3_RX", "S3_TX", "EN", "BOOT"], g_c,
         "do sterowania (ESP32 glowny): 1 GND, 2 RX0 S3 <- TX GPIO41, 3 TX0 S3 -> RX GPIO42, 4 EN <- GPIO39 (otwarty dren), 5 BOOT <- GPIO40 (otwarty dren)"),
        ("J5", "5V", "CONN_2", ["+5V", "GND"], g_c, "z przetwornicy 12 V -> 5 V (min. 1,5 A): 1 +5 V, 2 GND"),
        ("J6", "BOOT", "PAD", ["BOOT"], g_e, "pole na przewod do GPIO0 modulu (styk przycisku BOOT po stronie GPIO0, nie masy)"),
        ("J12", "EN", "PAD", ["EN"], g_e, "pole na przewod do EN modulu (styk przycisku RESET po stronie EN, nie masy)"),
        ("R1", "100R", "R", ["BL_G", "BL"], g_e, "szeregowo w linii podswietlenia (wejscie BLK modulu ekranu)"),
        ("C1", "100u 25V", "CP", ["+5V", "GND"], g_e, "elektrolit 100 uF przy wejsciu 5 V"),
        ("C2", "10u 16V", "CP", ["3V3", "GND"], g_e, "zasilanie ekranow 3,3 V"),
        ("C3", "100n", "C", ["3V3", "GND"], g_e, "ceramiczny 100 nF X7R raster 5 mm"),
    ]


VOLT = {"+5V": 5, "GND": 0}


def board_small():
    NAME = "esp_wyswietlaczy"
    W, H = 60, 44
    g_e, g_c, g_mh = "ESP WYSWIETLACZY", "ZLACZA", "OTWORY"
    comps = common(g_e, g_c) + [("MH%d" % k, "M3", None, {}, g_mh, "") for k in (1, 2, 3, 4)]
    fixed = {"U1": (30, 44 - 12.35, "T", "S3ZERO"),
             "MH1": (4.2, 4.2, "", "MH"), "MH2": (55.8, 4.2, "", "MH"), "MH3": (4.2, 39.8, "", "MH"), "MH4": (55.8, 39.8, "", "MH")}
    auto = [("J1", (5, 24, "T", ["H8"])), ("J2", (55, 24, "T", ["H8"])),
            ("J4", (24, 3.5, "T", ["H5H", "H5"])), ("J3", (40, 3.5, "T", ["H4H", "H4"])), ("J5", (49, 3.5, "T", ["H2H", "H2"])),
            ("J6", (44, 40, "T", ["PAD"])), ("J12", (44, 34, "T", ["PAD"])), ("R1", (9, 7, "T", ["R05V", "R05"])),
            ("C1", (13, 39, "T", ["CP6"])), ("C2", (49, 32, "T", ["CP6"])), ("C3", (49, 18, "T", ["C5"]))]
    return build(NAME, "Williamson KT88 - ESP wyswietlaczy (ESP32-S3-Zero) + zlacza ekranow", W, H, comps, fixed, auto,
                 [(45, 10.5, "ESP LCD v1.0", 0.8)])


def board_long():
    NAME = "front_williamson"
    W, H = 230, 40
    X0, ZT = 85.0, 84.0                      # plytka: X 85-315, Z 44-84 (obudowa: X od lewej patrzac od przodu)
    xy = lambda X, Z: (X0 + W - X, ZT - Z)   # strona GORA = widok od wnetrza obudowy, wiec X obudowy rosnie w lewo
    g_e, g_c, g_k, g_mh = "ESP WYSWIETLACZY", "ZLACZA", "ENKODERY, IR, PRZYCISK", "OTWORY"
    comps = common(g_e, g_c)
    comps += [
        ("SW1", "PEC11R selektor", "ENCODER_SW", {"A": "ENC2_A", "C": "GND", "B": "ENC2_B", "S1": "ENC2_SW", "S2": "GND"}, g_k,
         "enkoder selektora (Bourns PEC11R-42xxF-S0024 z dluga osia); po stronie DOL, os przez sciane; uchwyty bez masy"),
        ("SW2", "PEC11R glosnosc", "ENCODER_SW", {"A": "ENC_A", "C": "GND", "B": "ENC_B", "S1": "ENC_SW", "S2": "GND"}, g_k,
         "enkoder glosnosci; po stronie DOL"),
        ("J7", "STER_J9", "CONN_5", ["ENC_A", "ENC_B", "ENC_SW", "BTN", "GND"], g_c,
         "do sterowania J9 (ta sama kolejnosc): 1 ENC_A, 2 ENC_B, 3 ENC_SW, 4 BTN, 5 GND"),
        ("J8", "ENC_SEL", "CONN_4", ["ENC2_A", "ENC2_B", "ENC2_SW", "GND"], g_c,
         "enkoder selektora -> ESP32 glowny GPIO21 / GPIO47 / GPIO48 (dolutowana listwa DevKitC, docs/10 2.2), 4 GND"),
        ("J9", "PRZYCISK", "CONN_2", ["BTN", "GND"], g_c, "przycisk wlaczania na froncie (styk NO); podswietlenie LED osobno"),
        ("J10", "STER_J7", "CONN_3", ["3V3_STER", "IR", "GND"], g_c, "do sterowania J7 (ta sama kolejnosc): 1 3V3 sterowania, 2 IR, 3 GND"),
        ("J11", "TSOP", "CONN_3", ["IR", "GND", "VS_IR"], g_c, "do odbiornika TSOP38238 za okienkiem IR: 1 OUT, 2 GND, 3 VS (kolejnosc nozek TSOP)"),
        ("R2", "100R", "R", ["3V3_STER", "VS_IR"], g_k, "filtr zasilania odbiornika IR (wg karty TSOP)"),
        ("C4", "10u 16V", "CP", ["VS_IR", "GND"], g_k, "filtr zasilania odbiornika IR"),
    ]
    comps += [("MH%d" % k, "M3", None, {}, "OTWORY", "") for k in range(1, 9)]
    sel, vol = xy(300, 53), xy(100, 53)      # patrzac od przodu: glosnosc z lewej (X 100), selektor z prawej (X 300)
    fixed = {"SW1": (sel[0], sel[1], "B", "EC11"), "SW2": (vol[0], vol[1], "B", "EC11"),
             "U1": (xy(200, 0)[0], H - 12.35, "T", "S3ZERO"),
             }
    for k, (x, y) in enumerate(MH_LONG):
        fixed["MH%d" % (k + 1)] = (x, y, "", "MH")
    lcdL, lcdR = xy(165, 0)[0], xy(235, 0)[0]
    auto = [("J1", (lcdL, 34, "T", ["H8H", "H8"])), ("J2", (lcdR, 34, "T", ["H8H", "H8"])),
            ("J4", (88, 4, "T", ["H5H", "H5"])), ("J3", (140, 4, "T", ["H4H", "H4"])), ("J5", (158, 4, "T", ["H2H", "H2"])),
            ("J6", (130, 29, "T", ["PAD"])), ("J12", (130, 22, "T", ["PAD"])), ("R1", (96, 20, "T", ["R05V", "R05"])),
            ("C1", (134, 26, "T", ["CP6"])), ("C2", (134, 18, "T", ["CP6"])), ("C3", (134, 10, "T", ["C5"])),
            ("J7", (192, 4, "T", ["H5H", "H5"])), ("J8", (40, 4, "T", ["H4H", "H4"])), ("J9", (212, 4, "T", ["H2H", "H2"])),
            ("J10", (8, 10, "T", ["H3", "H3H"])), ("J11", (30, 14, "T", ["H3", "H3H"])),
            ("R2", (44, 14, "T", ["R05V", "R05"])), ("C4", (52, 22, "T", ["CP6"]))]
    return build(NAME, "Williamson KT88 - front: ESP wyswietlaczy + enkodery + IR + przycisk", W, H, comps, fixed, auto,
                 [(54, 27, "WILLIAMSON FRONT v1.2", 0.9)])


def build(NAME, title, W, H, comps, fixed, auto, texts):
    b = Board(NAME, title, W, H)
    pos = dict(fixed); pos.update({r: (p[0], p[1], p[2], p[3][0]) for r, p in auto})
    for (ref, value, symbol, nets, group, note) in comps:
        x, y, side, fk = pos[ref]
        b.add(ref, value, symbol, F[fk], x, y, nets, group, note, side or "T")
    Board.VOLT = VOLT
    b.failed = b.autoplace([r for r, p in auto], dict(auto), list(fixed))
    b.texts = texts
    return b


def schematic(b):
    S = WiredSch(b, ("A4", 11693, 8268))
    refs = {c.ref: c for c in b.comps}
    P = S.put
    P("U1", None, 3000, 3800)
    col = [("J1", 6200, 1800), ("J2", 6200, 3200), ("J3", 6200, 4500), ("J4", 6200, 5600), ("J5", 6200, 6600),
           ("J6", 1200, 6900), ("J12", 1200, 6500), ("R1", 1600, 2000), ("C1", 2200, 7000), ("C2", 2800, 7000), ("C3", 3400, 7000)]
    if "SW1" in refs:
        col += [("SW1", 8800, 1700), ("SW2", 8800, 2900), ("J7", 10600, 2400), ("J8", 10600, 1300), ("J9", 10600, 3500),
                ("J10", 10600, 5000), ("J11", 10600, 6100), ("R2", 8800, 5000), ("C4", 9300, 5400)]
    for ref, x, y in col:
        P(ref, None, x, y)
    notes = [(800, 1000, b.title),
             (800, 1120, "ESP32-S3-Zero wg Waveshare (USB-C na dole). GPIO0 i EN nie sa na listwach: przewody z J6 BOOT i J12 EN do styku przyciskow BOOT / RESET."),
             (800, 1240, "UART0 GPIO43/44 <-> sterownik GPIO42/41 (921600 b/s, wgrywanie programu przez sterownik, docs/10 12.3).")]
    if "SW1" in refs:
        notes.append((7600, 7700, "Enkodery po stronie DOL (do sciany przedniej); uchwyty MP bez polaczenia z masa (obudowa = PE)."))
        notes.append((7600, 7820, "3V3_STER (sterownik) i 3V3 (S3-Zero) to rozne zasilania - NIE laczyc."))
    for x, y, t in notes:
        S.note(x, y, t, 60)
    S.autolabel()
    return S


if __name__ == "__main__":
    import netclasses
    for fn, out, rd in ((board_small, "esp_wyswietlaczy", "CZYTAJ_MNIE_front.txt"), (board_long, "front", "CZYTAJ_MNIE_front.txt")):
        b = fn()
        export(b, schematic, os.path.abspath(os.path.join(D, "..", "..", "pcb", out)), b.name, HV, rd, vp=(int(b.w * 5.5) + 70, int(b.h * 5.5) + 70))
