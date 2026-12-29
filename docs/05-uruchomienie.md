# Uruchomienie krok po kroku (płytka Onyxa VA1523 + toroid)

> ⚠️ Ua ok. 465 V, a na zimno i przy wysokim napięciu sieci więcej. Filtry rozładowują się przez rezystory 560 k i dzielnik żarzenia, to może trwać kilka minut. Pracuj jedną ręką, przed dotknięciem płytki mierz napięcie.

Oznaczenia dla lewego kanału (1xx). Prawy kanał: to samo z 2xx.

## Punkty pracy (szacunek, Ua ≈ 465 V)

| Stopień | Lampa | Ua | Ia | Uk | Uwagi |
|---|---|---|---|---|---|
| Wejście | ½ 6SN7 (V1B) | ≈ 95 V | 4,3 mA | 2,0 V | R103 33k, NFB na R105 470 Ω, R104 zwora, C102 brak |
| Katodyna | ½ 6SN7 (V1A) | ≈ 180 V | 4,5 mA | ≈ 98 V | R107 / R108 22k |
| Driver | 6SN7 (V2A, V2B) | ≈ 144 V | 2× 5 mA | 3,9 V | wspólny R110 390 Ω, bez balansu AC |
| Końcówka | 2× KT88 UL | ≈ 465 V | 50–55 mA | – | 0,50–0,55 V na R123/R124 (10 Ω), Ug1 ok. −45…−55 V |
| Uaa | – | ≈ 377 V | ok. 19 mA | – | za R128 4k7 |
| Podniesienie żarzenia | – | ≈ 86 V | – | – | R236/R237 300k/68k; w lewym kanale R136/R137 brak – wlutować |

## Przed pierwszym włączeniem

1. Obejrzyj płytkę: luty, elektrolity (wybrzuszenia, wycieki), przebarwienia przy rezystorach mocy. Wyczyść kurz, wysusz (płytka leżała na strychu).
2. Ustaw zworki B101–B104 pod własne uzwojenia. Sieć UaFF-L2 (środek żarzenia KT88) idzie do masy przez punkt C108/C126/R142, więc R11/R12 niepotrzebne.
   Wlutuj brakujące **R136 300k 2 W (min. 500 V) i R137 68k** w lewym kanale (jak R236/R237) i sprawdź, czy jest C124.
3. Wlut dodatkowy RL 100 Ω / 2 W między odczep 4 Ω a COM (przy złączach albo przy transformatorze).
4. P101/P102 (i P201/P202) ustaw tak, żeby suwak dawał **maksimum ujemnego napięcia**.

## Kolejność

1. **Sam zasilacz, bez lamp,** przez żarówkę w szereg z siecią albo autotransformator. Podnoś napięcie powoli, żeby uformować elektrolity, które długo nie pracowały. Sprawdź Bias-L (ok. −80 V) i zakres na suwakach (ok. −19…−80 V).
2. **Tanie lampy,** rezystor 4 Ω / 50 W na odczepie 4 Ω, **J102 odłączone** (bez sprzężenia zwrotnego).
3. Po nagrzaniu zmierz Ua, Uaa i napięcia z tabeli. Podnoś prąd KT88 potencjometrami do 0,50–0,55 V na R123/R124, różnica w parze najwyżej ok. 10 mV (1 mA). Przy toroidzie to ważne.
4. Zmierz prądy obu triod V2 (spadki na R115/R116). Do drivera daj lampę, której połówki mają najbliższe prądy.
5. Jeśli Uaa wyraźnie odbiega od ok. 380–420 V, skoryguj R128/R228.
6. **Podłącz J102 do odczepu 8 Ω** (R129 15k, ok. 12 dB). Jeśli wzmocnienie wzrośnie zamiast spaść albo pojawi się wzbudzenie, wyłącz i zamień końce uzwojenia wtórnego.
7. Prostokąt 1 kHz i 10 kHz na 4 Ω, potem z dołożonym 0,1–0,47 µF równolegle. Jeśli zbocza dzwonią, wlutuj C123/C223 i dobierz od ok. 33 pF w górę (do ok. 150 pF).
8. Obserwuj membrany przy włączaniu i wyłączaniu. Powolne pompowanie: zwiększ C105/C106 z 220 nF do 470 nF (biegun z ok. 7 Hz na ok. 3 Hz, dalej od bieguna C103/C104 ok. 11 Hz przy R111/R112 300k).
9. Po kilku godzinach grania i po pierwszych tygodniach ponownie wyrównaj bias.

## Pierwsze uruchomienie w obudowie: etapy, bez sterownika ESP32

> Program sterownika jest na etapie 1 (pomiary symulowane, [firmware/sterownik](../firmware/sterownik/README.md)). Jego zabezpieczenia **nie widzą** jeszcze prawdziwych prądów ani napięć. Dlatego płytkę Onyxa uruchamiamy **bez sterowania**, przekaźnikami płytki zasilacza sterowanymi ręcznie. Zabezpieczeniem jesteś Ty: ogranicznik (żarówka albo autotransformator), mierniki i palec na wyłączniku.

### Co przygotować

- Ogranicznik prądu: żarówka **100 W** (do etapów bez lamp) i **200 W** albo dwie 100 W równolegle (z lampami: samo żarzenie KT88 i 6SN7 to ok. 55 W). Albo autotransformator z amperomierzem.
- Dwa mierniki, w tym jeden na krokodylkach (1000 V DC), izolowane krokodylki, rozładowywacz: rezystor 10 kΩ / 5 W na przewodach z krokodylkami.
- Zasilacz 12 V (np. ładowarka 12 V / 1 A albo laboratoryjny) i 4 przełączniki albo przewody do ręcznego załączania K1–K4.
- Dwa obciążenia **4 Ω / min. 50 W** (sztuczne obciążenie) na odczepy 4 Ω toroidów; zwory (zwarte RCA) na wejścia Onyxa.
- **Tanie lampy** (docs/01, docs/03): KT88 z tańszej serii i radzieckie 6N8S/6N9S.

### Ręczne sterowanie przekaźnikami K1–K4

Cewki K1–K4 są na płytce zasilacza, złącza **J16** (+12 V, RLY1, RLY2) i **J17** (+12 V, RLY3, RLY4). Sterowanie normalnie zwiera RLYx do masy (ULN2803). Ręcznie:

- **+12 V** zasilacza → J16 pin 1 i J17 pin 1,
- **masa** zasilacza 12 V przez przełącznik → RLY1 (K1), RLY2 (K2), RLY3 (K3), RLY4 (K4).

Przewody od strony płytki zasilacza prowadź z dala od styków 230 V i anod. Kolejność **włączania**: K1 → po 2 s K2 → **nagrzewanie min. 45–60 s** → K3 → po 2 s K4. **Wyłączanie**: K4 i K3 → po kilku sekundach K2 i K1. Nigdy K3 przed K1 (anody bez biasu).

### Etap 0: bez zasilania

1. Przeróbki z listy wyżej: R136/R137 w lewym kanale, R123/R124/R223/R224 10 Ω 1 % (albo zmierzone), zworki B101–B104, RL 100 Ω / 2 W na 4 Ω–COM.
2. **P101/P102/P201/P202 na maksimum ujemnego napięcia.**
3. Elektrolity anodowe (pary 120 µF / 400 V szeregowo): kierunek, rezystory wyrównujące przy każdej parze.
4. Omomierzem: środek R132/R133 do masy ok. 0 Ω, nóżka 2 lub 7 podstawki KT88 (J105) do masy ok. 390 Ω bez lamp (195 Ω z lampami), nóżka 7 lub 8 podstawki 6SN7 do masy kilkadziesiąt kΩ (docs/09, 9.5); Ua-L i Ua-P do masy: odczyt rośnie (ładują się kondensatory), bez zwarcia; Bias do masy bez zwarcia.
5. PE: bolec PE gniazda do każdej części obudowy < 0,1 Ω (obudowa/CZYTAJ_MNIE.txt, UZIEMIENIE OCHRONNE).
6. Płytki selektora, UL, głośników i sterowania mogą być już zamontowane, ale **sterowanie J2 odłączone** od J16/J17. Przełącznik kolumn bez zasilania łączy kolumny z Marantzem, a płytka UL zostawia tryb UL, więc obie są w bezpiecznym stanie.

### Etap 1: transformator TR1 sam

TR1 do J5 płytki zasilacza, wtórne **rozłączone**, odizolowane. Ręcznie K1, potem K2, przez żarówkę 100 W (żarówka ledwo się żarzy, gdy TR1 jest bez obciążenia; świeci jasno → zwarcie, wyłącz). Zmierz napięcia bez obciążenia (wyjdą o 5–10 % wyższe niż znamionowe): S1 345/360/375 V, S2 i S3 ok. 6,6–7 V, S4 ok. 60–63 V. Oznacz przewody.

### Etap 2: płytka zasilacza, bez płytki Onyxa

S1 do J7, S4 do J10, przewody J8/J9/J11/J12 na razie niepodłączone i odizolowane. K1 + K2: na J11/J12 ok. 60 V AC. K3: na J8/J9 przez R_IN ok. 360–380 V AC, K4 je zwiera. Sprawdź, że **bez K3** na J8/J9 nie ma napięcia. Bezpieczniki F3/F4 całe.

### Etap 3: płytka Onyxa bez lamp

Podłącz żarzenie (J104/J204, J105/J205), bias (J11 → J106, J12 → J206) i anody (J8 → J103, J9 → J203), J13 (Ua-L) i dławiki L106/L206. Żarówka 100 W.

1. **K1 + K2:** żarzenie 6,3–7 V AC na podstawkach (KT88 nóżki 2–7, 6SN7 nóżki 7–8), podniesienie żarzenia 6SN7 ok. 86 V DC względem masy (przy pustych podstawkach może być wyższe). **Bias-L i Bias-P ok. −80 V.** Na nóżce 5 każdej podstawki KT88 (siatka 1) ok. −75…−80 V, a kręcąc P101 sprawdź zakres do ok. −19 V. **Wróć na maksimum ujemnego.**
2. **K3, potem K4:** Ua-L i Ua-P bez obciążenia ok. **500–530 V** (szczyt S1). Podnoś autotransformatorem powoli albo przez żarówkę: kondensatory, które długo leżały, formują się. Środek każdej pary elektrolitów ok. połowy Ua (każdy < 400 V). Uaa za R128/R228 bez lamp prawie jak Ua.
3. **Wyłącz** (K4, K3, potem K2, K1) i zmierz, jak szybko spada Ua: poniżej 50 V po ok. 25–60 s. Dioda HV gaśnie przy kilkudziesięciu woltach.
4. Kilka cykli włącz–wyłącz, obserwuj, czy nic się nie grzeje (rezystory 10 W, R134/R234, mostki).

### Etap 4: lampy

**Lampy wkładaj tylko przy wyłączonym zasilaniu i rozładowanych kondensatorach** (Ua < 20 V, zmierzone). Wszystkie potencjometry biasu na maksimum ujemnego.

1. Włóż 6SN7 i KT88 (tanie), **J102 i J202 odłączone** (bez NFB), obciążenie 4 Ω na odczepach 4 Ω (np. na J2 / J5 płytki głośników albo wprost na toroidzie), zwory na wejściach. Żarówka 200 W albo autotransformator.
2. **K1 + K2**, nagrzewanie **60 s**. Sprawdź bias na nóżkach 5 KT88: nadal ok. −75…−80 V.
3. **K3 + K4.** Od razu mierz spadki na R123, R124, R223, R224 (miernik na krokodylkach, 2 V DC): **1 mV = 0,1 mA**. Przy maksymalnym ujemnym biasie prąd jest mały (kilka–kilkanaście mA). **Wyłącz natychmiast**, jeśli którykolwiek > 0,8 V (80 mA), anoda świeci na czerwono, żarówka świeci jasno, coś dymi lub iskrzy.
4. Po 5 min podnoś prąd po kolei, na przemian, do **0,50–0,55 V** (50–55 mA), różnica w parze ≤ 10 mV. Po 15–20 min popraw. Potem zdejmij żarówkę (pełna sieć) i popraw jeszcze raz.
5. Zmierz napięcia z tabeli punktów pracy, prądy triod drivera (R115/R116), Uaa (R128/R228).
6. Dalej jak w punktach 6–9 listy „Kolejność” wyżej: NFB (J102 na 8 Ω, kontrola fazy), prostokąt na oscyloskopie, C123.
7. Pierwszy odsłuch: zwykłe tanie głośniki, cicho. Kolumny docelowe dopiero po kilku godzinach bez problemów.

### Etap 5: sterownik ESP32 (gdy program dojdzie do etapu 2+)

1. Sterownik osobno: środowisko `bench`, przekaźniki z diodami zamiast cewek, test sekwencji i alarmów (README programu).
2. Pomiary (`amp`, etap 2): porównaj z miernikiem ADS1115 na sterowaniu J4/J5 (prądy, Bias-L, Ua), kalibracja `cal`.
3. Podłącz sterowanie J2 do J16/J17 zamiast ręcznych przełączników, pierwsze uruchomienia nadal z miernikiem na R123/R124.
4. Korekta biasu J10 na końcu: DAC na środek, potencjometrami 52 mA, dopiero potem automat (docs/09, 9.4).
5. Przełącznik kolumn, UL / trioda, selektor, wyświetlacze.

## Elementy do sprawdzenia lub zmiany

| Element | Wartość Onyxa | Od czego zależy | Co zrobić |
|---|---|---|---|
| R129 / R229 | 15k (płytka) | przekładnia TR-OUT i odczep | start 15k z odczepu 8 Ω (ok. 12 dB, czułość ok. 0,65 V); przy problemach ze stabilnością 22k (ok. 10 dB) |
| C123 / C223 | n.m. | TR-OUT na wysokich częstotliwościach | dobrać na oscyloskopie, 33–150 pF, jeśli potrzeba |
| R102 / C101 (R202 / C201) | n.m. | stabilność na w.cz. | tylko gdy C123 nie wystarczy: start 1k2 + 680 pF, dobór prostokątem (100 nF ze schematu to pomyłka) |
| R128 / R228 | 4k7 3 W | Ua z własnego zasilacza | Uaa ok. 380–420 V |
| odczep S1 TR1 | – | Ua | 345 / 360 / 375 V, cel Ua ok. 465 V |
| P101/P102, R139/R140, R119/R120 | 20k / 4k7 / 68k (płytka) | napięcie uzwojenia biasu | przy −80 V zakres ok. −19…−80 V; zostawić, chyba że korekta ESP32 ma być pełna (wtedy 47k / 47k / 470k, patrz docs/09) |
| L106 / L206 | 10 H / 400 mA | – | po jednym dławiku na kanał, min. 200 mA |
| R134 / R234 | 5,1 Ω (płytka) | uzwojenie anodowe | zostawić |
| R136 / R137 | brak (L), 300k / 68k (P) | Ua | wlutować w lewym 300k 2 W + 68k, podniesienie ok. 86 V |
| R125 / R126 | 150 Ω (płytka) | – | zostawić; przy UL/trioda można 270 Ω 2 W |
| R141 / R142 | 47 Ω / 47 Ω (płytka) | – | filtr biasu, zostawić |
| wejście | – | – | kondensator 220 nF folia szeregowo (z R101 220k: ok. 3 Hz) |
| RL (dodatek) | – | – | 100 Ω / 2 W między 4 Ω a COM |
