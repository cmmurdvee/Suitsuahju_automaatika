# Suitsuahju automaatika — ESP32 / MicroPython 1.0.0

Kooli IoT ja robootika projekt: nelja temperatuurisondi järgi juhitav suitsuahju demoseade. ESP32 loob oma Wi-Fi võrgu; telefoni veebiliides ja puuteekraan näitavad mõõtmisi ning võimaldavad protsessi juhtida. Internetti pole vaja.

**See tervikpakett sisaldab kokkupandud seadme riistvaraseadistust.** Andurid, servod, ekraan, ventilaator ja summer on lubatud. Käivitamisel liiguvad servod parkasendisse; protsess jääb peatatud olekusse. Teisel seadmel kontrolli enne toite andmist viiguplaani ja kalibreeringut.

## Kiire algus

1. Loe [paigaldusjuhendit](docs/PAIGALDAMINE.md). Töötavat seadet ei pea selle arhiivi pärast üle kirjutama.
2. ESP32-le läheb ainult `esp32/` kausta **sisu**, sealhulgas `www/`.
3. Ühenda telefon võrku **Suitsuahi-DEMO**, demoparool **Suitsuahi2026**.
4. Ava käsitsi **http://192.168.4.1**. Interneti puudumise teade selles võrgus on ootuspärane.

Parool on siin avalik demoparool. Enne muud kasutust muuda seda `config.py` failis.

## Funktsioonid

- 4 × DS18B20: kamber ülemine/alumine, Liha 1 / Liha 2; sondid määratakse püsiva ROM-aadressiga.
- AM2302: välisõhu temperatuur ja suhteline niiskus.
- 2 × MG996R: kambri- ja möödaviigusiiber, mõõdetud impulsspiiridega.
- 5 V Sunon ventilaator, BC337 kaudu sisse/välja juhtimine kambri temperatuurierinevuse järgi.
- Aktiivne BeStar piesosummer, BC337 kaudu hoiatusheli.
- ILI9341 draiveriga SPI-ekraan ja XPT2046 puude; kolm lehte.
- Mõlemale lihale oma nimetus, kogus, sihttemperatuur ja hoiatus.
- Seadete salvestamine, temperatuurigraafik ja lihtne soojenemistrendil põhinev ajaprognoos.
- Anduririkke ja ületemperatuuri korral veaolek ning parkimine; automaatne protsessi taaskäivitamine puudub.
- Simulatsioon arvutis ja ESP32-l.

## Juhendid

| Fail | Sisu |
|---|---|
| [PAIGALDAMINE](docs/PAIGALDAMINE.md) | Thonny, failide kopeerimine, varukoopia, Wi-Fi, reset |
| [UHENDUSED](docs/UHENDUSED.md) | Klemmid 1–30, andurid, servod, toide, ekraan ja transistorid |
| [TOOLOOGIKA](docs/TOOLOOGIKA.md) | Tegelik juhtloogika, seaded ja piirangud |
| [TESTIMINE](docs/TESTIMINE.md) | Tehtud riistvarakatsed ja terviktesti kontrollleht |
| [GITHUB](docs/GITHUB.md) | Hoidla loomine ja selle paketi üleslaadimine |
| [3D](cad/README.md) | Kaasasolevad prindifailid |

## Arvutis käivitamine

Vaja Python 3.10 või uuemat; lisapakette pole vaja.

```bash
python preview_pc.py
```

Ava http://127.0.0.1:8080. Eelvaade lülitab riistvara jooksvalt välja ja kasutab simulatsiooni; `config.py` faili ei muudeta. Eelvaate seaded salvestatakse kohalikku `esp32/settings.json` faili.

```bash
python -m unittest discover -s tests -v
```

GitHub Actions käivitab arvutitestid automaatselt. Riistvara eraldi testkoodid on kaustas `hardware_tests/`; neid ei kopeerita ESP32-le automaatselt käivituvate failidena.

## Valmidus

Andurid, ekraan, servod, ventilaator ja summer on päris seadmel katsetatud. Ventilaatori automaatne käivitumine ning liha sihttemperatuuri heliteavitus on kasutaja poolt kinnitatud. Kahe lihasondi eraldi hoiatuse ja seadete taaskäivituse-järgse säilimise lõplik kontroll on kontrolllehel eraldi märgitud. Päris kuuma suitsuahju juhtimine pole veel valideeritud.

Autorid: projektimeeskond. Avatud lähtekoodi litsentsi pole selles paketis valitud.
