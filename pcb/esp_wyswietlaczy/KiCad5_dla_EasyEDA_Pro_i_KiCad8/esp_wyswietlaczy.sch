EESchema Schematic File Version 4
EELAYER 30 0
EELAYER END
$Descr A4 11693 8268
encoding utf-8
Sheet 1 1
Title "Williamson KT88 - ESP wyswietlaczy (ESP32-S3-Zero) + zlacza ekranow"
Date ""
Rev "0.4"
Comp ""
Comment1 "Soloist 88 Stereo"
Comment2 ""
Comment3 ""
Comment4 ""
$EndDescr
$Comp
L williamson:ESP32_S3_ZERO U1
U 1 1 57CBBBD4
P 3000 3800
F 0 "U1" H 2550 3190 50  0000 L CNN
F 1 "ESP32-S3-Zero" H 2550 3270 50  0000 L CNN
F 2 "williamson:Waveshare_ESP32-S3-Zero_Socket" H 3000 3800 50  0001 C CNN
F 3 "~" H 3000 3800 50  0001 C CNN
F 4 "LCSC" H 3000 3800 50  0001 C CNN "Supplier"
F 5 "C7509520" H 3000 3800 50  0001 C CNN "Supplier Part"
	1    3000 3800
	1    0    0    -1  
$EndComp
$Comp
L williamson:CONN_8 J1
U 1 1 5A91B54A
P 6200 1800
F 0 "J1" H 6050 1260 50  0000 L CNN
F 1 "LCD_L" H 6050 1340 50  0000 L CNN
F 2 "williamson:PinHeader_1x08_P2.54" H 6200 1800 50  0001 C CNN
F 3 "~" H 6200 1800 50  0001 C CNN
F 4 "LCSC" H 6200 1800 50  0001 C CNN "Supplier"
F 5 "C2337" H 6200 1800 50  0001 C CNN "Supplier Part"
	1    6200 1800
	1    0    0    -1  
$EndComp
$Comp
L williamson:CONN_8 J2
U 1 1 5398E4F0
P 6200 3200
F 0 "J2" H 6050 2660 50  0000 L CNN
F 1 "LCD_R" H 6050 2740 50  0000 L CNN
F 2 "williamson:PinHeader_1x08_P2.54" H 6200 3200 50  0001 C CNN
F 3 "~" H 6200 3200 50  0001 C CNN
F 4 "LCSC" H 6200 3200 50  0001 C CNN "Supplier"
F 5 "C2337" H 6200 3200 50  0001 C CNN "Supplier Part"
	1    6200 3200
	1    0    0    -1  
$EndComp
$Comp
L williamson:CONN_4 J3
U 1 1 549FD466
P 6200 4500
F 0 "J3" H 6050 4160 50  0000 L CNN
F 1 "VU" H 6050 4240 50  0000 L CNN
F 2 "williamson:PinHeader_1x04_P2.54_H" H 6200 4500 50  0001 C CNN
F 3 "~" H 6200 4500 50  0001 C CNN
F 4 "LCSC" H 6200 4500 50  0001 C CNN "Supplier"
F 5 "C492412" H 6200 4500 50  0001 C CNN "Supplier Part"
	1    6200 4500
	1    0    0    -1  
$EndComp
$Comp
L williamson:CONN_5 J4
U 1 1 5AFB41C5
P 6200 5600
F 0 "J4" H 6050 5210 50  0000 L CNN
F 1 "LACZE" H 6050 5290 50  0000 L CNN
F 2 "williamson:PinHeader_1x05_P2.54_H" H 6200 5600 50  0001 C CNN
F 3 "~" H 6200 5600 50  0001 C CNN
F 4 "LCSC" H 6200 5600 50  0001 C CNN "Supplier"
F 5 "C74252" H 6200 5600 50  0001 C CNN "Supplier Part"
	1    6200 5600
	1    0    0    -1  
$EndComp
$Comp
L williamson:CONN_2 J5
U 1 1 5DFC7153
P 6200 6600
F 0 "J5" H 6050 6360 50  0000 L CNN
F 1 "5V" H 6050 6440 50  0000 L CNN
F 2 "williamson:PinHeader_1x02_P2.54_H" H 6200 6600 50  0001 C CNN
F 3 "~" H 6200 6600 50  0001 C CNN
F 4 "LCSC" H 6200 6600 50  0001 C CNN "Supplier"
F 5 "C74252" H 6200 6600 50  0001 C CNN "Supplier Part"
	1    6200 6600
	1    0    0    -1  
$EndComp
$Comp
L williamson:PAD J6
U 1 1 54F520E9
P 1200 6900
F 0 "J6" H 1280 6880 50  0000 L CNN
F 1 "BOOT" H 1280 6960 50  0000 L CNN
F 2 "williamson:WirePad_3.5" H 1200 6900 50  0001 C CNN
F 3 "~" H 1200 6900 50  0001 C CNN
	1    1200 6900
	1    0    0    -1  
$EndComp
$Comp
L williamson:PAD J12
U 1 1 5CC68736
P 1200 6500
F 0 "J12" H 1280 6480 50  0000 L CNN
F 1 "EN" H 1280 6560 50  0000 L CNN
F 2 "williamson:WirePad_3.5" H 1200 6500 50  0001 C CNN
F 3 "~" H 1200 6500 50  0001 C CNN
	1    1200 6500
	1    0    0    -1  
$EndComp
$Comp
L williamson:R R1
U 1 1 588A2D13
P 1600 2000
F 0 "R1" H 1660 1980 50  0000 L CNN
F 1 "100R" H 1660 2060 50  0000 L CNN
F 2 "williamson:R_Axial_0.5W_P12.7_V" H 1600 2000 50  0001 C CNN
F 3 "~" H 1600 2000 50  0001 C CNN
F 4 "LCSC" H 1600 2000 50  0001 C CNN "Supplier"
F 5 "C172966" H 1600 2000 50  0001 C CNN "Supplier Part"
	1    1600 2000
	1    0    0    -1  
$EndComp
$Comp
L williamson:CP C1
U 1 1 5B530E03
P 2200 7000
F 0 "C1" H 2300 6980 50  0000 L CNN
F 1 "100u 25V" H 2300 7060 50  0000 L CNN
F 2 "williamson:CP_Radial_D6.3_P2.5" H 2200 7000 50  0001 C CNN
F 3 "~" H 2200 7000 50  0001 C CNN
F 4 "LCSC" H 2200 7000 50  0001 C CNN "Supplier"
F 5 "C112509" H 2200 7000 50  0001 C CNN "Supplier Part"
	1    2200 7000
	1    0    0    -1  
$EndComp
$Comp
L williamson:CP C2
U 1 1 525A5FB9
P 2800 7000
F 0 "C2" H 2900 6980 50  0000 L CNN
F 1 "10u 16V" H 2900 7060 50  0000 L CNN
F 2 "williamson:CP_Radial_D6.3_P2.5" H 2800 7000 50  0001 C CNN
F 3 "~" H 2800 7000 50  0001 C CNN
F 4 "LCSC" H 2800 7000 50  0001 C CNN "Supplier"
F 5 "C216288" H 2800 7000 50  0001 C CNN "Supplier Part"
	1    2800 7000
	1    0    0    -1  
$EndComp
$Comp
L williamson:C C3
U 1 1 555D6F2F
P 3400 7000
F 0 "C3" H 3500 6980 50  0000 L CNN
F 1 "100n" H 3500 7060 50  0000 L CNN
F 2 "williamson:C_Box_P5_7x4" H 3400 7000 50  0001 C CNN
F 3 "~" H 3400 7000 50  0001 C CNN
F 4 "LCSC" H 3400 7000 50  0001 C CNN "Supplier"
F 5 "C84772" H 3400 7000 50  0001 C CNN "Supplier Part"
	1    3400 7000
	1    0    0    -1  
$EndComp
Wire Wire Line
	2300 3400 2400 3400
Wire Wire Line
	2300 3500 2400 3500
Wire Wire Line
	2300 3600 2400 3600
Wire Wire Line
	2300 3700 2400 3700
Wire Wire Line
	2300 3800 2400 3800
Wire Wire Line
	2300 4200 2400 4200
Wire Wire Line
	3600 3400 3700 3400
Wire Wire Line
	3600 3500 3700 3500
Wire Wire Line
	3600 3700 3700 3700
Wire Wire Line
	3600 3800 3700 3800
Wire Wire Line
	3600 3900 3700 3900
Wire Wire Line
	3600 4000 3700 4000
Wire Wire Line
	3600 4100 3700 4100
Wire Wire Line
	3600 4200 3700 4200
Wire Wire Line
	5800 1450 5900 1450
Wire Wire Line
	5800 1550 5900 1550
Wire Wire Line
	5800 1650 5900 1650
Wire Wire Line
	5800 1750 5900 1750
Wire Wire Line
	5800 1850 5900 1850
Wire Wire Line
	5800 1950 5900 1950
Wire Wire Line
	5800 2050 5900 2050
Wire Wire Line
	5800 2150 5900 2150
Wire Wire Line
	5800 2850 5900 2850
Wire Wire Line
	5800 2950 5900 2950
Wire Wire Line
	5800 3050 5900 3050
Wire Wire Line
	5800 3150 5900 3150
Wire Wire Line
	5800 3250 5900 3250
Wire Wire Line
	5800 3350 5900 3350
Wire Wire Line
	5800 3450 5900 3450
Wire Wire Line
	5800 3550 5900 3550
Wire Wire Line
	5800 4350 5900 4350
Wire Wire Line
	5800 4450 5900 4450
Wire Wire Line
	5800 4550 5900 4550
Wire Wire Line
	5800 4650 5900 4650
Wire Wire Line
	5800 5400 5900 5400
Wire Wire Line
	5800 5500 5900 5500
Wire Wire Line
	5800 5600 5900 5600
Wire Wire Line
	5800 5700 5900 5700
Wire Wire Line
	5800 5800 5900 5800
Wire Wire Line
	5800 6550 5900 6550
Wire Wire Line
	5800 6650 5900 6650
Wire Wire Line
	950 6900 1050 6900
Wire Wire Line
	950 6500 1050 6500
Wire Wire Line
	1600 1750 1600 1850
Wire Wire Line
	1600 2150 1600 2250
Wire Wire Line
	2200 6750 2200 6850
Wire Wire Line
	2200 7150 2200 7250
Wire Wire Line
	2800 6750 2800 6850
Wire Wire Line
	2800 7150 2800 7250
Wire Wire Line
	3400 6750 3400 6850
Wire Wire Line
	3400 7150 3400 7250
Text Label 2300 3400 2    50   ~ 0
+5V
Text Label 2300 3500 2    50   ~ 0
GND
Text Label 2300 3600 2    50   ~ 0
3V3
Text Label 2300 3700 2    50   ~ 0
VU_L
Text Label 2300 3800 2    50   ~ 0
VU_R
Text Label 2300 4200 2    50   ~ 0
BL_G
Text Label 3700 3400 0    50   ~ 0
S3_TX
Text Label 3700 3500 0    50   ~ 0
S3_RX
Text Label 3700 3700 0    50   ~ 0
SCK
Text Label 3700 3800 0    50   ~ 0
MOSI
Text Label 3700 3900 0    50   ~ 0
DC
Text Label 3700 4000 0    50   ~ 0
CS_L
Text Label 3700 4100 0    50   ~ 0
CS_R
Text Label 3700 4200 0    50   ~ 0
LCD_RST
Text Label 5800 1450 2    50   ~ 0
GND
Text Label 5800 1550 2    50   ~ 0
3V3
Text Label 5800 1650 2    50   ~ 0
SCK
Text Label 5800 1750 2    50   ~ 0
MOSI
Text Label 5800 1850 2    50   ~ 0
LCD_RST
Text Label 5800 1950 2    50   ~ 0
DC
Text Label 5800 2050 2    50   ~ 0
CS_L
Text Label 5800 2150 2    50   ~ 0
BL
Text Label 5800 2850 2    50   ~ 0
GND
Text Label 5800 2950 2    50   ~ 0
3V3
Text Label 5800 3050 2    50   ~ 0
SCK
Text Label 5800 3150 2    50   ~ 0
MOSI
Text Label 5800 3250 2    50   ~ 0
LCD_RST
Text Label 5800 3350 2    50   ~ 0
DC
Text Label 5800 3450 2    50   ~ 0
CS_R
Text Label 5800 3550 2    50   ~ 0
BL
Text Label 5800 4350 2    50   ~ 0
3V3
Text Label 5800 4450 2    50   ~ 0
GND
Text Label 5800 4550 2    50   ~ 0
VU_L
Text Label 5800 4650 2    50   ~ 0
VU_R
Text Label 5800 5400 2    50   ~ 0
GND
Text Label 5800 5500 2    50   ~ 0
S3_RX
Text Label 5800 5600 2    50   ~ 0
S3_TX
Text Label 5800 5700 2    50   ~ 0
EN
Text Label 5800 5800 2    50   ~ 0
BOOT
Text Label 5800 6550 2    50   ~ 0
+5V
Text Label 5800 6650 2    50   ~ 0
GND
Text Label 950 6900 2    50   ~ 0
BOOT
Text Label 950 6500 2    50   ~ 0
EN
Text Label 1600 1750 1    50   ~ 0
BL_G
Text Label 1600 2250 3    50   ~ 0
BL
Text Label 2200 6750 1    50   ~ 0
+5V
Text Label 2200 7250 3    50   ~ 0
GND
Text Label 2800 6750 1    50   ~ 0
3V3
Text Label 2800 7250 3    50   ~ 0
GND
Text Label 3400 6750 1    50   ~ 0
3V3
Text Label 3400 7250 3    50   ~ 0
GND
Text Notes 800 1000 0    60   ~ 16
Williamson KT88 - ESP wyswietlaczy (ESP32-S3-Zero) + zlacza ekranow
Text Notes 800 1120 0    60   ~ 16
ESP32-S3-Zero wg Waveshare (USB-C na dole). GPIO0 i EN nie sa na listwach: przewody z J6 BOOT i J12 EN do styku przyciskow BOOT / RESET.
Text Notes 800 1240 0    60   ~ 16
UART0 GPIO43/44 <-> sterownik GPIO42/41 (921600 b/s, wgrywanie programu przez sterownik, docs/10 12.3).
NoConn ~ 2400 3900
NoConn ~ 2400 4000
NoConn ~ 2400 4100
NoConn ~ 3600 3600
$EndSCHEMATC
