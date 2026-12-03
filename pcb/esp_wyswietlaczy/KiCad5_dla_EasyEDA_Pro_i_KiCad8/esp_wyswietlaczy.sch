EESchema Schematic File Version 4
EELAYER 30 0
EELAYER END
$Descr A4 11693 8268
encoding utf-8
Sheet 1 1
Title "Williamson KT88 - ESP wyswietlaczy (LOLIN S3 Mini) + zlacza ekranow"
Date ""
Rev "0.4"
Comp ""
Comment1 "Soloist 88 Stereo"
Comment2 ""
Comment3 ""
Comment4 ""
$EndDescr
$Comp
L williamson:LOLIN_S3_MINI U1
U 1 1 57CBBBD4
P 3000 3800
F 0 "U1" H 2550 2840 50  0000 L CNN
F 1 "LOLIN S3 Mini" H 2550 2920 50  0000 L CNN
F 2 "williamson:LOLIN_S3_Mini_Socket" H 3000 3800 50  0001 C CNN
F 3 "~" H 3000 3800 50  0001 C CNN
F 4 "LCSC" H 3000 3800 50  0001 C CNN "Supplier"
F 5 "C30734" H 3000 3800 50  0001 C CNN "Supplier Part"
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
	2300 3050 2400 3050
Wire Wire Line
	2300 3150 2400 3150
Wire Wire Line
	2300 3350 2400 3350
Wire Wire Line
	2300 3550 2400 3550
Wire Wire Line
	2300 3650 2400 3650
Wire Wire Line
	2300 3750 2400 3750
Wire Wire Line
	2300 3950 2400 3950
Wire Wire Line
	2300 4250 2400 4250
Wire Wire Line
	2300 4350 2400 4350
Wire Wire Line
	2300 4450 2400 4450
Wire Wire Line
	2300 4550 2400 4550
Wire Wire Line
	3600 3650 3700 3650
Wire Wire Line
	3600 3950 3700 3950
Wire Wire Line
	3600 4050 3700 4050
Wire Wire Line
	3600 4550 3700 4550
Wire Wire Line
	3600 4650 3700 4650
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
Text Label 2300 3050 2    50   ~ 0
EN
Text Label 2300 3150 2    50   ~ 0
VU_R
Text Label 2300 3350 2    50   ~ 0
SCK
Text Label 2300 3550 2    50   ~ 0
MOSI
Text Label 2300 3650 2    50   ~ 0
DC
Text Label 2300 3750 2    50   ~ 0
3V3
Text Label 2300 3950 2    50   ~ 0
VU_L
Text Label 2300 4250 2    50   ~ 0
BL_G
Text Label 2300 4350 2    50   ~ 0
LCD_RST
Text Label 2300 4450 2    50   ~ 0
CS_R
Text Label 2300 4550 2    50   ~ 0
CS_L
Text Label 3700 3650 0    50   ~ 0
GND
Text Label 3700 3950 0    50   ~ 0
S3_TX
Text Label 3700 4050 0    50   ~ 0
S3_RX
Text Label 3700 4550 0    50   ~ 0
GND
Text Label 3700 4650 0    50   ~ 0
+5V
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
Williamson KT88 - ESP wyswietlaczy (LOLIN S3 Mini) + zlacza ekranow
Text Notes 800 1120 0    60   ~ 16
Piny S3 Mini wg Wemos sch/dim_s3_mini_v1.0.0 (widok z gory, USB-C na dole). GPIO0 nie jest na listwach: przewod z J6 BOOT do przycisku '0'.
Text Notes 800 1240 0    60   ~ 16
UART0 GPIO43/44 <-> sterownik GPIO42/41 (921600 b/s, wgrywanie programu przez sterownik, docs/10 12.3).
NoConn ~ 2400 3250
NoConn ~ 2400 3450
NoConn ~ 2400 4050
NoConn ~ 2400 4150
NoConn ~ 2400 4650
NoConn ~ 3600 3050
NoConn ~ 3600 3150
NoConn ~ 3600 3250
NoConn ~ 3600 3350
NoConn ~ 3600 3450
NoConn ~ 3600 3550
NoConn ~ 3600 3750
NoConn ~ 3600 4150
NoConn ~ 3600 4250
NoConn ~ 3600 4350
NoConn ~ 3600 4450
$EndSCHEMATC
