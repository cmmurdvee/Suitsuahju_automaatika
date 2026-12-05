# Tööloogika

## Käivitamine ja peatamine

Pärast sisselülitamist on seade peatatud: kambri siiber suletud, möödaviik avatud ja ventilaator väljas. Reguleerimine algab veebiliidese nupust **Käivita**. Selleks peavad mõlemad kambriandurid andma värske näidu ning temperatuur peab jääma alla ületemperatuuri piiri.

**Peata** lõpetab reguleerimise ja viib väljundid algasendisse. Voolukatkestuse järel eelmist töötsüklit ei jätkata.

## Temperatuuri reguleerimine

Reguleerimiseks kasutatakse ülemise ja alumise kambrianduri keskmist.

- Kui keskmine on sihist rohkem kui hüstereesi võrra madalam, avaneb kambri siiber ja sulgub möödaviik.
- Kui keskmine on sihist rohkem kui hüstereesi võrra kõrgem, sulgub kambri siiber ja avaneb möödaviik.
- Sihi ümber olevas hüstereesivahemikus siibrite asendit ei muudeta.

Liikumine toimub sammudena. Vaikimisi muutub avatus 5 protsendipunkti iga 5 sekundi järel. Protsent näitab kästud avatust, mitte mõõdetud võlliasendit.

Ventilaator lülitub töötava protsessi ajal sisse, kui kambriandurite erinevus on vähemalt `fan_delta`. Erinevuse vähenemisel alla selle piiri lülitub välja. Eraldi ventilaatori hüstereesi ei kasutata.

## Algväärtused

| Seade | Väärtus |
|---|---:|
| Kambri sihttemperatuur | 80 °C |
| Liha 1 sihttemperatuur | 72 °C |
| Liha 2 sihttemperatuur | 72 °C |
| Ületemperatuuri piir | 110 °C |
| Kambri hüsterees | ±2 °C |
| Siibri samm | 5 protsendipunkti |
| Sammude vahe | 5 s |
| Ventilaatori käivituspiir | 5 °C erinevus |

Salvestatud `settings.json` väärtused asendavad algväärtusi. Liha sihttemperatuur tuleb valida valmistatava toidu järgi; 72 °C on programmi algväärtus.

## Liha ja heliteavitus

Liha 1 ja Liha 2 seadistatakse eraldi. Mõlemale saab anda nimetuse, koguse ning sihttemperatuuri. Kui sondi näit jõuab sihini või üle selle, kuvatakse vastava liha hoiatus. Töötava protsessi ajal lülitub sisse ka summer.

Summer annab pidevat heli. Liha sihi hoiatus ei peata kambri reguleerimist. Heli lõpeb protsessi peatamisel või temperatuuri langemisel alla sihi. Veaoleku heli võib ka peatatud seadmel jätkuda.

Nimetus ja kogus on kirjeldavad väljad. Need ei muuda reguleerimist ega ajaprognoosi. Kasutamata lihasondi eraldi väljalülitamise seadistust pole; puuduv lihasond annab hoiatuse.

## Anduririke ja ületemperatuur

Kambrianduri puudumine või üle 8 sekundi vanune näit peatab töötava protsessi. Ületemperatuuri tuvastamiseks kasutatakse kuumemat kambriandurit, mitte keskmist. Mõlemal juhul lähevad siibrid parkasendisse, ventilaator lülitub välja ja tekib veaolek.

Pärast vea põhjuse kõrvaldamist tuleb protsess käsitsi uuesti käivitada. AM2302 või lihasondi puudumine kuvatakse hoiatusena, kuid kambri reguleerimist ei peatata.

Seadmel pole sõltumatut riistvaralist temperatuurikaitset, siibrite asendiandureid ega ventilaatori pöörlemise tagasisidet. Parkimine tähendab servodele antud käsku; see ei kinnita mehhanismi tegelikku asendit.

## Graafik ja prognoos

Temperatuuriajaloos hoitakse kuni 60 punkti, ligikaudu üks minutis. Ajalugu on muutmälus ning tühjeneb reseti ja uue töötsükli alguses.

Liha valmimisaja prognoos arvutatakse viimase tõusutrendi põhjal. Selleks on vaja vähemalt viie minuti andmeid. Prognoos ei arvesta lihaliigi ega massiga ning seda ei kuvata, kui sobiv tõusutrend puudub.

Soojuse vähenemise hoiatus põhineb kambri temperatuuri langusel pikema aja jooksul, kui kambrisiiber on täielikult avatud. See aitab märgata võimalikku kütuse lõppemist, kuid eraldi kütuseandurit ei kasutata.

## Veebiliides ja API

Veebiliides töötab ESP32 kohalikus võrgus. HTML ja JavaScript on seadmes, väliseid veebiteeke ei laadita.

| Päring | Otstarve |
|---|---|
| GET `/api/state` | Näidud, seaded, väljundite käsud ja hoiatused |
| POST `/api/settings` | Seadete salvestamine |
| POST `/api/start` | Reguleerimise käivitamine |
| POST `/api/stop` | Peatamine |
| POST `/api/simulation` | Simuleeritud näitude muutmine simulatsioonirežiimis |

POST-päringud kasutavad JSON-i ja päist `X-Smoker: 1`. Päis aitab piirata juhuslikke päringuid, kuid pole autentimine. Server kasutab HTTP-d ja on mõeldud kohalikku võrku; seda ei avata internetti.
