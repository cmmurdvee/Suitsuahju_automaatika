# Paigaldamine

## ESP32

Projekt kasutab ESP32_GENERIC MicroPythonit. Katsetatud versioon on 1.29.0. Failide kopeerimiseks ja käsurea kasutamiseks sobib Thonny.

1. Ühenda ESP32 USB-ga arvutisse ning vali Thonnys interpretaatoriks **MicroPython (ESP32)** ja õige port.
2. Ava **View → Files** ning peata töötav programm nupuga **Stop**.
3. Kopeeri arvutis oleva `esp32/` kausta sisu seadme juurkausta. Kopeeri ka `www/` koos selle sisuga.
4. Vajuta seadmel **EN/RESET**. Käsurealt saab sama teha käsuga `import machine; machine.reset()`.

Seadme juurkaustas peab olema `main.py`, mitte alamkaust `/esp32/main.py`. Kohandatud `boot.py` pole vajalik.

Enne olemasoleva tarkvara uuendamist salvesta arvutisse seadme `config.py` ja `settings.json`. Viimane sisaldab veebis salvestatud sihttemperatuure, nimetusi ja koguseid ning seda pole hoidlas kaasas.

## Failid seadmes

| Fail | Ülesanne |
|---|---|
| main.py | Käivitamine, Wi-Fi ja ülesannete ajastamine |
| config.py | Seadme konfiguratsioon |
| pins.py | GPIO-d ja klemmide vastavus |
| sensors.py | DS18B20 ja AM2302 lugemine |
| control.py | Temperatuuri ja siibrite juhtloogika |
| actuators.py | Servo-, ventilaatori- ja summeriväljundid |
| settings.py | Seadete kontroll ja salvestamine |
| trends.py | Temperatuuriajalugu ja ajaprognoos |
| display.py, tft_driver.py | Ekraan ja puute lugemine |
| web.py | HTTP-server ja API |
| www/index.html | Telefoni veebiliides |

`config.py` sisaldab selle seadme nelja sondi ROM-aadresse ja kalibreeritud servopiire. Teisel koostul tuleb need enne kasutamist üle kontrollida. Riistvara on konfiguratsioonis lubatud; reset viib siibrid parkasendisse.

## Telefon

Ühenda võrku **Suitsuahi-DEMO**, parooliga **Suitsuahi2026**, ja ava **http://192.168.4.1**. Võrk ei paku internetiühendust. Kui telefon küsib, kas ühendus säilitada, vali jah. Automaatset sisselogimisakent pole.

Thonny Stop peatab ka veebiserveri. Wi-Fi võib seejuures nähtavaks jääda. Põhiprogrammi taastamiseks vajuta EN/RESET. Sama tuleb teha pärast üksiktesti käivitamist. Veebifaili uuendamise järel ava telefonis leht uuesti; vajadusel kasuta privaatset vahelehte.

## Toide

Tavatoide tuleb USB-toiteallikast tehtud kahejuhtmelise kaabliga: **+5 V → 5 V siin**, **GND → GND-siin**. Sealt läheb 5 V klemmile 16 / VIN ning GND ESP32 maandusele. Servod, ventilaator ja summer saavad toite otse 5 V siinilt. Eraldi 3,3 V siini toidab ESP32 klemm 1.

Kui ESP32 USB-pesa ühendada programmeerimiseks arvutiga, eemalda enne 5 V siini ja VIN-i vaheline juhe, kuni konkreetse plaadi toiteisolatsioon on kontrollitud. Ühine GND jääb alles. Välisest 5 V siinist saab sel ajal toita täitureid; ESP32 saab toite arvutist.

Toiteallika ja kaabli valikul arvesta mõlema MG996R samaaegse koormusega. Liiga suur pingelang võib põhjustada servo tõmblemist või ESP32 taaskäivitumist.

## Simulatsioon

ESP32-l saab simulatsiooni lubada seadistusega `SOURCE = 'simulation'`. Siis saab veebis andurite näite sisestada ning füüsilisi servo-, ventilaatori- ja summeriväljundeid ei käivitata. Ekraani kasutamine on eraldi seadistatav.

Arvutis käivita hoidla juurkaustas `python preview_pc.py` ning ava **http://127.0.0.1:8080**. Eelvaade valib simulatsiooni ise ega muuda `config.py` faili. Veebis salvestatud eelvaateseaded tekivad arvuti `esp32/settings.json` faili.
