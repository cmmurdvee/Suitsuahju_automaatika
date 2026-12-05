# Testimine

## Riistvara

Katsed on tehtud kokkupandud demoseadmel. Allpool on 05.12.2026 seisuga kontrollitud funktsioonid.

| Katse | Tulemus |
|---|---|
| Neli DS18B20 sondi | Kõik sondid leiti ja nende temperatuurid loeti välja |
| AM2302 | Temperatuur ja niiskus loeti välja; näidisnäit 25,1 °C ja 54,8% |
| Ekraan | Näidud kuvatakse ja puudutusega saab kolme lehe vahel liikuda |
| Servo 1 | Kinni 900 µs, lahti 1900 µs |
| Servo 2 | Kinni 850 µs, lahti 1900 µs |
| Käivita ja Peata | Siibrid liiguvad vastavalt töö- ja parkimiskäskudele |
| Wi-Fi ja veebiliides | Telefon ühendub ning näidud uuenevad |
| Kahe liha seaded | Veebis on mõlemale lihale eraldi vorm |
| Summer | Kolm lühikest testpiiksu toimisid |
| Liha sihttemperatuuri hoiatus | Sihttemperatuuri saavutamisel kostis helisignaal |
| Ventilaator | Kolm sisse-välja tsüklit toimisid |
| Ventilaatori automaatjuhtimine | Kambri temperatuurierinevus käivitas ventilaatori; veebinäit vastab olekule |

## Automaattestid

Testid käivitatakse hoidla juurkaustas:

```bash
python -m unittest discover -s tests -v
```

Versiooni 1.0.0 kontrollis läbisid **27 testi**. Testidega kaetakse:

- Siibrite liikumissuund, ajastatud sammud ja hüsterees.
- Kambrianduri rike, aegunud näit ja ületemperatuur.
- Peatamine ning uue töötsükli käivitamine.
- Seadete valideerimine, failist laadimine ja salvestamine.
- Mõlema liha eraldi sihttemperatuurid, hoiatused ja prognoos.
- HTTP-päringud, veebifaili edastamine ja vigaste päringute tagasilükkamine.
- Ekraani SPI-käsud ja puute järel lehevahetus.
- Väljundite polaarsus ning kalibreeritud servoimpulsid.

GPIO- ja SPI-liidesed on arvutitestides asendatud testobjektidega. Kahe liha sõltumatu hoiatuse ning seadete püsimise kontroll on automaattestides eraldi; riistvaratabel kirjeldab ainult seadmel kinnitatud katseid.

Veebiliidese JavaScripti süntaks ja arvuti eelvaate HTTP-olekuvastus on samuti kontrollitud.

## Üksiktestid Thonnys

| Fail | Kontroll |
|---|---|
| [test_ds18b20.py](../hardware_tests/test_ds18b20.py) | Sondide aadressid ja temperatuurid |
| [test_am2302.py](../hardware_tests/test_am2302.py) | Õhutemperatuur ja niiskus |
| [test_summer.py](../hardware_tests/test_summer.py) | Kolm lühikest helisignaali |
| [test_ventilaator.py](../hardware_tests/test_ventilaator.py) | Kolm sisse-välja tsüklit |

Peata põhiprogramm ja käivita sobiv test Thonnys rohelise Run-nupuga. Ära salvesta testi `main.py` asemele. Testi lõpetamise järel käivitab EN/RESET taas tavaprogrammi.

## Katsete ulatus

Need tulemused puudutavad demokoostu. Lahendust pole katsetatud kuuma suitsuahju töös ega pikaajalisel maksimaalsel koormusel. Arvutitestid kontrollivad tarkvara loogikat; need ei asenda toite, ühenduste ja mehhaanika kontrollimist.
