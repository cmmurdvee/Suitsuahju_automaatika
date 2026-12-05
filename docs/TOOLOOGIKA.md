# Tarkvara tegelik tööloogika

## Käivitamine ja peatamine

Seade käivitub peatatud olekus; Servo 1 suletud ja Servo 2 avatud, ventilaator väljas. Veebis „Käivita” alustab reguleerimist ainult siis, kui mõlemad kambriandurid annavad värske näidu ja ületemperatuuri pole. „Peata” viib siibrid parkasendisse ja ventilaatori välja. Liha sihttemperatuur üksi protsessi ei peata.

## Vaikeseaded uuel seadmel

| Seade | Väärtus |
|---|---:|
| Kambri siht | 80 °C |
| Liha 1 siht | 72 °C |
| Liha 2 siht | 72 °C |
| Ületemperatuuri piir | 110 °C |
| Hüsterees | ±2 °C |
| Siibri samm | 5 protsendipunkti |
| Sammude vahe | 5 s |
| Ventilaatori temperatuurierinevuse piir | 5 °C |

Olemasoleva `settings.json` väärtused jäävad nende asemel kehtima. 72 °C on tarkvara algväärtus, mitte kõigi lihaliikide toiduohutussoovitus.

Reguleerimine kasutab kahe kambrianduri keskmist: alla sihi miinus hüsterees avab kambrit ja sulgeb möödaviiku; üle sihi pluss hüsterees teeb vastupidi. Hüstereesivahemikus hoiab asendit.

Ventilaator on töötava protsessi ajal sees, kui ülemise ja alumise anduri absoluutne erinevus on **vähemalt fan_delta**. Sellest allpool lülitub välja. Eraldi ventilaatori hüstereesi pole. Peatatud protsessis on ventilaator väljas.

## Liha ja summer

Mõlemal lihal on oma nimetus, kogus ja sihttemperatuur. Kui vastav näit on sihiga võrdne või kõrgem, ilmub selle liha hoiatus. Töötava protsessi ajal aktiveerub summer. Heli on aktiivse summeri pidev sisselülitus, mitte eraldi piiksude muster; heli lõpeb peatamisel või kui näit langeb alla sihi. Veaolekus võib summer edasi töötada ka peatatud seadmel.

Nimetus ja kogus on kirjeldavad väljad. Kogus ei muuda juhtimisalgoritmi ega soojenemistrendi prognoosi. Kasutamata lihasondi eraldi keelamise lülitit praegu pole; puuduv sond annab hoiatuse ega peata kambri reguleerimist.

## Rikked ja piirangud

Kambrianduri puudumine või üle 8 s vanune näit peatab töötava protsessi ning lukustab vea. Ületemperatuuri kontroll kasutab kuumemat kambriandurit, mitte keskmist. Pärast põhjuse kõrvaldamist tuleb protsess käsitsi käivitada; toite taastumine ei taasta töötavat olekut.

AM2302 või lihasondi puudumine kuvatakse hoiatusena. See ei ole sõltumatu riistvaraline temperatuurikaitse. Süsteemil pole siibri asendi, ventilaatori pöörlemise ega kütte väljalülitamise tagasisidet. Kambri vea korral tähendab parkimine ainult servo käsku ja ventilaatori väljalülitamist.

Graafikus hoitakse RAM-is kuni 60 punkti, ligikaudu üks minutis. Uus käivitamine ja reset tühjendavad ajaloo. Ajaprognoos põhineb vähemalt viieminutilisel tõusutrendil ning on ligikaudne; see pole lihaliigi ega massi põhine küpsemismudel. „Puit otsas” laadne soojuse vähenemise hoiatus on ainult trendipõhine nõuanne, mitte eraldi kütuseanduri mõõtmine.

## Failid

`main.py`: ülesanded ja AP; `sensors.py`: andurid; `control.py`: juhtloogika; `actuators.py`: GPIO/PWM; `settings.py`: valideerimine ja salvestamine; `web.py`: kohalik HTTP/API; `www/index.html`: võrguvaba veebiliides; `display.py` ja `tft_driver.py`: ekraan/puude; `trends.py`: ajalugu ja prognoos; `config.py` / `pins.py`: riistvaraseaded.

API: GET `/api/state`, POST `/api/settings`, `/api/start`, `/api/stop`, `/api/simulation`. POST kasutab JSON-i ja päist `X-Smoker: 1`. See ei ole kasutaja autentimine. Veebiserver kasutab HTTP-d ja on mõeldud kohalikule demovõrgule; ära ava seda internetti.
