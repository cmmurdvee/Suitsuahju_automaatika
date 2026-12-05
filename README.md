# Suitsuahju automaatika

ESP32-l põhinev suitsuahju juhtseade, mis valmis IoT ja robootika kursuse projektina. Seade mõõdab temperatuuri suitsukambri üla- ja alaosas ning kahes lihatükis. Kahe servoga saab muuta suitsu liikumist läbi kambri ja möödaviigu. Ventilaator aitab kambri temperatuuri ühtlustada ning summer annab märku liha sihttemperatuuri saavutamisest.

Juhtimine käib telefoni veebilehelt. ESP32 loob oma Wi-Fi võrgu, mistõttu pole vaja internetti ega eraldi ruuterit. Näidud on ka karbi puuteekraanil.

## Riistvara

| Osa | Ülesanne |
|---|---|
| ESP32 | Andurite lugemine, juhtimine ja veebiserver |
| 4 × DS18B20 | Kaks kambri- ja kaks lihatemperatuuri |
| AM2302 / DHT22 | Välisõhu temperatuur ja niiskus |
| 2 × MG996R servo | Kambri- ja möödaviigusiiber |
| Sunon 5 V ventilaator | Õhu segamine kambris |
| BeStar BPT-24CXLF summer | Heliteavitus |
| SPI-puuteekraan | Näidud ja lehevahetus |
| BC337 transistorid | Ventilaatori ja summeri lülitamine |

Korpus, ekraanikonsool, servoalus ja siibrid on 3D-prinditud. Andurid ja servod on ühendatud otse klemmliistule ning toitesiinidele. Toide tuleb USB-kaabli kaudu 5 V ja GND siinidele; ESP32 saab selle VIN-i kaudu. Täpne skeem on [ühendusjuhendis](docs/UHENDUSED.md).

## Kasutamine

1. Paigalda ESP32-le MicroPython ja kopeeri seadmesse [esp32](esp32/) kausta sisu. Täpsemalt: [paigaldamine](docs/PAIGALDAMINE.md).
2. Ühenda telefon Wi-Fi võrku **Suitsuahi-DEMO**. Parool on **Suitsuahi2026**.
3. Ava **http://192.168.4.1**.
4. Määra kambri sihttemperatuur ning mõlemale lihale oma nimetus, kogus ja sihttemperatuur. Salvesta seaded ja vajuta **Käivita**.
5. **Peata** sulgeb kambri siibri, avab möödaviigu ja lülitab ventilaatori välja.

Käivitamisel jääb protsess peatatud olekusse. Seaded säilivad failis `settings.json`, kuid eelmist töötsüklit pärast voolukatkestust automaatselt ei jätkata. Liha sihttemperatuuri saavutamine annab hoiatuse; kambri reguleerimine jätkub.

Wi-Fi parool on demoseadme parool. Seda saab muuta failis [config.py](esp32/config.py). Samas failis on sondide aadressid, servode kalibreering ja riistvara lülitid. Kaasasolevas seadistuses on kõik väljundid lubatud.

## Hoidla sisu

| Kaust või fail | Sisu |
|---|---|
| [esp32/](esp32/) | Kogu seadmes töötav programm ja veebiliides |
| [docs/](docs/) | Paigaldus, ühendused, tööloogika ja testitulemused |
| [cad/](cad/) | 3D-prindifailid koos mudelite juhenditega |
| [hardware_tests/](hardware_tests/) | Andurite, summeri ja ventilaatori üksiktestid |
| [tests/](tests/) | Arvutis käivitatavad automaattestid |
| [preview_pc.py](preview_pc.py) | Veebiliidese eelvaade simuleeritud näitudega |

## Arvutis proovimine

Vaja on Python 3.10 või uuemat. Lisateeke pole vaja.

```bash
python preview_pc.py
```

Ava **http://127.0.0.1:8080**. Eelvaade kasutab simuleeritud andureid ja füüsilisi väljundeid ei juhi.

Testide käivitamine:

```bash
python -m unittest discover -s tests -v
```

GitHub Actions käivitab samad testid koodi üleslaadimisel ja pull request'i korral.

## Dokumentatsioon

- [Paigaldamine ja ühendamine telefoniga](docs/PAIGALDAMINE.md)
- [Elektriühendused ja klemmide tabel](docs/UHENDUSED.md)
- [Juhtloogika ja seaded](docs/TOOLOOGIKA.md)
- [Testitulemused](docs/TESTIMINE.md)
- [Prinditavad osad](cad/README.md)

Praegune koost on suitsuahju tööpõhimõtet näitav demoseade. Komponendid ja juhtimine on katsestendil läbi proovitud; kuuma suitsuahju töös pole lahendust katsetatud. Servo asend ja ventilaatori olek on juhtkäsud, mitte eraldi tagasisidega mõõtmised.

Vigadest ja muudatusettepanekutest saab teada anda hoidla **Issues** vaates. Lisa kirjeldusele võimalusel veateade ja sammud, millega probleem tekkis.
