# Paigaldamine ja taastamine

## Olemasolev töötav ESP32

Tee Thonnys seadme `config.py`, `settings.json` (kui olemas) ja kogu failisüsteemi koopia arvutisse. Töötav seade sisaldab juba katsetatud versiooni; repo ettevalmistamine ei nõua uuesti paigaldamist.

Kui taastad selle paketi: võrdle oma `config.py` käesolevaga. Kaasas on kinnitatud sondiaadressid, GPIO-d ja servo piirid. Ära kirjuta oma `settings.json` üle; paketis seda pole. Uuendus loeb varasemad ühised lihaseaded ning säilitab need kahe eraldi liha väljadeks.

## Uus / taastatav ESP32

1. Vali Thonnys MicroPython (ESP32) ning õige USB-port. Projektil on katsetatud ESP32_GENERIC MicroPython 1.29.0.
2. Vajuta Stop. Ava View → Files.
3. Kohalikult ava `esp32/`, seadmel ava juurkaust.
4. Märgi kõik selle kausta `.py` failid ja `www/` kaust, vali Upload to /. ESP32 juurkaustas peab olema `main.py`, mitte `/esp32/main.py`.
5. Seadme failid: `config.py`, `pins.py`, `settings.py`, `sensors.py`, `control.py`, `actuators.py`, `display.py`, `tft_driver.py`, `trends.py`, `web.py`, `main.py` ning `www/index.html`.
6. Kaasasolev riistvarakonfiguratsioon lubab kõik ühendatud väljundid. Esmalt kontrolli ühendusi; reset liigutab siibrid parkasendisse.
7. Vajuta EN/RESET. Või sisesta käsureal `import machine; machine.reset()`.

Olemasolevat `boot.py` faili pole vaja kustutada. See pakett ei vaja kohandatud boot.py faili.

## Wi-Fi ja telefon

- SSID `Suitsuahi-DEMO`; demoparool `Suitsuahi2026`.
- Ava **http://192.168.4.1**, mitte HTTPS. Automaatset sisselogimisakent pole.
- Vali telefonis selle internetita Wi-Fi ühenduse säilitamine.
- Thonny Stop peatab põhiprogrammi ja veebiserveri. Wi-Fi võib siiski nähtavaks jääda. Taaskäivita EN/RESET abil ja ära pärast seda Stop vajuta.
- Eraldi riistvaratesti ajal veebinäitu ei uuendata. Testi lõpus reset käivitab põhiprogrammi uuesti.
- Pärast veebifaili vahetamist sulge vana vaheleht ja ava leht uuesti; vajadusel kasuta privaatset vahelehte.

## Toide USB-ga töötamisel

USB toidab ESP32-t. Välise 5 V siini ühendus VIN-klemmile 16 jäta USB ajal lahti, kuni konkreetse plaadi toiteisolatsioon on kontrollitud. Välise toite GND ja ESP32 GND on ühised. Servod ning ventilaator saavad toite väliselt 5 V siinilt, mitte GPIO-lt ega 3,3 V väljundist.

## Simulatsioon ESP32-l

Määra `SOURCE = 'simulation'`. Andurite näite saab veebis sisestada ning füüsilisi servo-, ventilaatori- ja summeriväljundeid ei initsialiseerita. Ekraan on eraldi seadistatav. Arvuti eelvaade teeb need muudatused mälus ise.
