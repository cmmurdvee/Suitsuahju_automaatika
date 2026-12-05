# Katsetulemused ja lõppkontroll

Seis 05.12.2026. „Läbitud” tähendab kasutaja kinnitatud tegeliku seadme katset; arvutitestid on eraldi. Testimata samme ei märgita valmis tarkvara olemasolu põhjal läbituks.

| Katse | Seis / tõend |
|---|---|
| MicroPython ESP32-l | Läbitud: sys.implementation, 1.29.0 ESP32_GENERIC |
| 4 DS18B20 lugemine | Läbitud: neli ROM-aadressi ja temperatuurinäidud |
| Ekraan ja lehevahetus | Läbitud; 47 Ω taustvalgus, kolm lehte |
| Servo 1 piirid | Läbitud: kinni 900 µs, lahti 1900 µs |
| Servo 2 piirid | Läbitud: kinni 850 µs, lahti 1900 µs |
| Käivita / Peata siibrid | Läbitud: töö ajal 1 avaneb / 2 sulgub; peata 1 sulgub / 2 avaneb |
| Wi-Fi ja telefoni veeb | Läbitud; pärast resetti olekud klapivad |
| AM2302 | Läbitud: 25,1 °C / 54,8%; näidud ka telefonis |
| Summeri 3 piiksu test | Läbitud GPIO13 kaudu |
| Ventilaatori 3 sisse/välja tsüklit | Läbitud GPIO32 ja BC337 kaudu; diood paigaldatud |
| Ventilaator temperatuurierinevuse korral | Läbitud: automaatne käivitumine kinnitatud |
| Liha sihttemperatuuri heliteavitus | Läbitud vähemalt ühel lihasondil; kasutaja ei täpsustanud kumb |
| Mõlemad lihavormid veebis | Läbitud: eraldi Liha 1 ja Liha 2 nähtavad |
| Kahe liha eraldi hoiatused pärisanduritega | Lõppkontroll veel tegemata; arvutitestis kontrollitud |
| Seaded pärast päris ESP32 resetti | Lõppkontroll veel tegemata; arvutitestis salvestus kontrollitud |
| Ventilaatori automaatne seiskumine näitude ühtlustumisel | Lõppkontroll veel tegemata; arvutitestis loogika kontrollitud |
| Sooja vee terviktest / pikem koormustest | Veel tegemata |
| Päris kuuma suitsuahju katse | Veel tegemata |

## Homseks valmis kontrollleht — koodi muutmine pole vajalik

1. Märgi üles senised sihttemperatuurid. Määra veedemo jaoks kambri sihiks näiteks 35 °C, Liha 1 sihiks 30 °C ja Liha 2 sihiks 40 °C. Salvesta veebis.
2. Pane ainult kahe kambrianduri metallosad ühte veeanumasse. Hoia elektroonika ja juhtmeühendused kuivana. AM2302 jääb õhku.
3. Käivita, kui mõlemad kambriandurid näitavad värsket temperatuuri. Alla sihi peaks kambrisiiber sammhaaval avanema ja möödaviik sulguma.
4. Lisa sooja vett nii, et kambri keskmine ületaks sihi rohkem kui hüsterees. Oota vähemalt sammude vahe: siibrite liikumissuund pöördub.
5. Tekita kambriandurite vahel üle 5 °C erinevus: ventilaator sisse. Vii samasse vette tagasi ja oota näitude ühtlustumist: ventilaator välja. Võrdle telefoninäitu.
6. Hoia Liha 2 allpool oma sihti; soojenda Liha 1 üle sihi: ainult Liha 1 sihihoiatus, summer sees. Seejärel jahuta Liha 1 alla sihi ja soojenda Liha 2 üle selle sihi: Liha 2 hoiatus ja summer. Testi töötava protsessiga.
7. „Peata”: Servo 1 kinni, Servo 2 lahti, ventilaator välja; liha sihi heli lõpeb, kui veaolekut pole.
8. Muuda lihanimetusi, koguseid ja sihte, salvesta. EN/RESET järel ava veeb uuesti: väärtused säilinud, protsess peatatud. Taasta pärast testi soovitud tööseaded.
9. Valikuline kambrianduri rikkekatse: katkesta töötava protsessi ajal ühe kambrianduri ühendus sobiva pistikuga. Oota lugemistsüklit / aegumispiiri: veaolek ja parkimine. Ühenduse taastumine ei tohi ise protsessi uuesti käivitada.

Ületemperatuuri ja vananenud näidu stsenaariume saab ohutult uurida arvuti simulatsioonis; ära kuumuta veedemo jaoks andureid piirtemperatuurini. Reguleerimine on aeglane, 5% samm iga 5 s järel: kogu liikumine võtab aega.

## Eraldi testkoodid

Thonnys Stop → ava `hardware_tests/` sobiv fail → Run/roheline kolmnurk. Ära kirjuta neid `main.py` asemele. Testi järel EN/RESET taastab põhiprogrammi. Servo testi pole eraldi lisatud, et kalibreeritud mehhanismi ei liigutataks kogemata teistsuguste piiridega.

## Arvutitestid

`python -m unittest discover -s tests -v`. Testid kontrollivad reguleerimist, parkimist, rikkeid, seadeid, HTTP-piiranguid, kahte liha, ekraani draiveri protokolli ning trende. Need ei tõenda elektrilist sobivust ega päris ahju töökindlust.
