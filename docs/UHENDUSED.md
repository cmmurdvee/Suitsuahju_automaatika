# Ühendused

Klemminumber tähendab 30-kohalise liistu asukohta. Python `Pin(...)` kasutab GPIO numbrit. Need ei ole sama nummerdus.

## Klemmliist 1–30

| Klemm | ESP32 | Kasutus |
|---:|---|---|
| 1 | 3V3 | 3,3 V siini toide |
| 2 | GND | Ühine GND |
| 3 | GPIO15 | Vaba |
| 4 | GPIO2 | Vaba |
| 5 | GPIO4 | Vaba |
| 6 | GPIO16 | Servo 1, kamber |
| 7 | GPIO17 | Servo 2, möödaviik |
| 8 | GPIO5 | Vaba |
| 9 | GPIO18 | Ekraani SCK ja T_CLK |
| 10 | GPIO19 | Ekraani SDO/MISO ja T_DO |
| 11 | GPIO21 | Kõigi nelja DS18B20 DATA |
| 12 | GPIO3 | RX0 / USB jadaliides; ära kasuta lisaseadmele |
| 13 | GPIO1 | TX0 / USB jadaliides; ära kasuta lisaseadmele |
| 14 | GPIO22 | AM2302 DATA |
| 15 | GPIO23 | Ekraani SDI/MOSI ja T_DIN |
| 16 | VIN | ESP32 5 V sisend; USB kohta vt paigaldusjuhend |
| 17 | GND | Ühine GND |
| 18 | GPIO13 | Summeri BC337 juhtimine |
| 19 | GPIO12 | Vaba |
| 20 | GPIO14 | Vaba |
| 21 | GPIO27 | Ekraani CS |
| 22 | GPIO26 | Ekraani D/C |
| 23 | GPIO25 | Ekraani RESET |
| 24 | GPIO33 | Puute T_CS |
| 25 | GPIO32 | Ventilaatori BC337 juhtimine |
| 26 | GPIO35 | Vaba, ainult sisend |
| 27 | GPIO34 | Vaba, ainult sisend |
| 28 | GPIO39 | Vaba, ainult sisend |
| 29 | GPIO36 | Vaba, ainult sisend |
| 30 | EN | ESP32 enable/reset |

Vaba märge ei tähenda, et iga GPIO sobib piiranguteta igaks otstarbeks; mõnel on alglaadimisfunktsioon.

## Toitesiinid

Toitesisend on USB-kaablist tehtud kahejuhtmeline ühendus: USB-allika **+5 V → 5 V siin**, **GND → GND-siin**. 5 V siinilt läheb juhe **klemmile 16 / VIN** ning GND-siinilt ESP32 **GND-le (klemm 2 või 17)**. 3,3 V siin saab toite **klemmilt 1 / 3V3**. USB-kaabli puhul kinnita polaarsus mõõtmisega, mitte üksnes juhtme värvi järgi.

Toiteallikas ja kaabel peavad taluma kahe MG996R samaaegset koormust ilma liigse pingelanguta.

- Väline stabiliseeritud **5 V**: servod, ventilaator, summer; ESP32 VIN ainult sobiva toiteskeemi korral.
- **GND**: välise toite miinus, ESP32 GND, andurid, servod ja transistoride emitterid.
- **3,3 V**: ESP32 3V3 kaudu klemmilt 1; DS18B20, AM2302 ja ekraani seni katsetatud toide.
- Toiteploki vooluvaru peab katma mõlema MG996R käivitus- ja koormusvoolu. Servode toide vii otse toitesiinile, mitte läbi ESP32 plaadi. Ära anna 5 V GPIO-le ega 3V3 siinile.

## Temperatuurisondid: DS18B20

Kõigi sondide punane → 3,3 V, must → GND, kollane → ühine DATA → klemm 11. Üks **4,7 kΩ** takisti ühise DATA ja 3,3 V vahele. Takisti ei lähe järjestikku juhtmega.

| Roll | ROM-aadress | config.py võti |
|---|---|---|
| Kamber ülemine | `28ffc164801705e6` | upper |
| Kamber alumine | `28ed697706000060` | lower |
| Liha 1 | `28408c76060000f1` | meat1 |
| Liha 2 | `28e6b577060000e7` | meat2 |

DS18B20 sondid määratakse ROM-aadressi järgi. Sondi vahetamisel tuleb uuendada vastavat aadressi `config.py` failis.

## AM2302 / DHT22

Anduri võrega ja kirjaga esikülg enda poole, neli jalga all: vasakult **1 = 3,3 V; 2 = DATA → klemm 14; 3 = ühendamata; 4 = GND**. Eraldi **4,7 kΩ** takisti jalgade 1 ja 2 vahele. See ei jaga DS18B20 andmeliini ega selle takistit. Paigalda õhu kätte, eemal karbi soojusallikatest; ära pane AM2302 veetesti vette.

## Servod MG996R

Punane → väline 5 V, pruun → GND, oranž → vastava servo signaal. PWM 50 Hz.

| Servo | Signaal | Kinni | Lahti | Park |
|---|---|---:|---:|---|
| 1, kamber | klemm 6 / GPIO16 | 900 µs | 1900 µs | Kinni, 0% |
| 2, möödaviik | klemm 7 / GPIO17 | 850 µs | 1900 µs | Lahti, 100% |

Need piirid on selle konkreetse koostu juures katsetatud. Väiksem impulss sulgeb mõlemat. Tarkvara protsent on kästud avatus, mitte mõõdetud asend. Ära kasuta juhuslikku 0–180° programmi ega muuda piire pärast kinnitamist kontrollimata.

## BC337 transistoride jalad

Kasutatud BC337-25: **lame kirjaga külg enda poole, jalad allapoole: vasak kollektor (C), keskmine baas (B), parem emitter (E)**. Isoleeri ühendused nii, et need ei saaks omavahel kokku puutuda.

## Summer: BeStar BPT-24CXLF, aktiivne

- + märgiga jalg → 5 V.
- Teine jalg → summeri transistori kollektor.
- Emitter → GND.
- Klemm 18 / GPIO13 → **1 kΩ** → baas.
- **10 kΩ** baasi ja emitteri / GND vahele (1 kΩ takisti transistori-poolsel küljel).
- Juhtimine: GPIO HIGH = heli sees; LOW = heli väljas. Sisemine generaator tekitab heli, tarkvara juhib selle sisse/välja olekut.

## Ventilaator: Sunon MF40100V2-1000U-A99

Kleepsul **5 V, 0,65 W**, nimivool arvutuslikult umbes **130 mA**. Demo kasutab BC337, mitte releemoodulit.

- Punane → 5 V.
- Must → ventilaatori transistori kollektor, mitte otse GND.
- Emitter → GND.
- Klemm 25 / GPIO32 → **2 × 100 Ω järjestikku = 200 Ω** → baas.
- **10 kΩ** baasi ja emitteri / GND vahele.
- **1N4007** paralleelselt ventilaatori punase ja musta juhtmega: **triibuga katood punasele / +5 V**, triibuta anood mustale / kollektorile. Diood ei lähe järjestikku ventilaatoriga.
- GPIO HIGH = ventilaator sees; LOW = väljas. Pakis `FAN_ACTIVE_HIGH = True`.

Kaitsediood on koostule lisatud ja sisse/välja test on läbitud. Pideva töö puhul jälgi transistori kuumenemist; käivituse ja takistatud tiiviku vool võib nimivoolust erineda.

## Ekraan

VCC → 3,3 V; GND → GND. LED taustvalgus on katsetatud **47 Ω kaudu 3,3 V** pealt. CS/RESET/DC/SPI/touch ühendused on klemmide tabelis. T_IRQ ja SD-kaardi eraldi viigud on ühendamata. Tarkvara kasutab ILI9341 ja XPT2046 draiverit ning landscape 320 × 240 kuva; tootemooduli täpne tootjatähis pole kinnitatud.

## Juhtmete ühendamine

Sondid ja servod on ühendatud otse klemmliistule ning toitesiinidele. Kõigi nelja DS18B20 kollased DATA-juhtmed on ühises ühenduspunktis klemmi 11 taga, punased 3,3 V siinil ja mustad GND-siinil. Servode signaalid on klemmidel 6 ja 7, toide 5 V siinil ning GND ühine.

AM2302 ja summer jäävad karbi külge otse siseühendustega. Ventilaatorit lülitatakse transistoriga. Releemoodulit ega 230 V väljundit selles skeemis ei kasutata.
