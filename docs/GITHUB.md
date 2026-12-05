# Paketi lisamine GitHubi

See ZIP on hoidla sisu, mitte veel GitHubis avaldatud hoidla.

## Veebis

1. Paki ZIP arvutis lahti.
2. GitHub → New repository. Nimi näiteks `suitsuahju-automaatika`; nähtavus vali õpetaja nõude järgi. Ära loo seal eraldi README-d.
3. Create repository → uploading an existing file / Add file → Upload files.
4. Laadi üles lahtipakitud kausta **sisu**, mitte ZIP ega üks täiendav välimine kaust. README.md peab olema hoidla juurkaustas.
5. Veebi kaudu üles laadides võivad peidetud `.github/` ja `.gitignore` jääda valimata. Lisa need eraldi või kasuta allolevat Git-juhist.
6. Commit changes. Ava README ja kontrolli kaustade/juhendite linke.
7. Anna õpetajale hoidla URL. Privaatse hoidla korral anna õpetajale vajalik lugemisõigus.

## Gitiga

Käivita lahtipakitud paketi juurkaustas. Asenda URL enda loodud tühja hoidla URL-iga.

```bash
git init
git add .
git commit -m "Lisa suitsuahju automaatika tervikpakett 1.0.0"
git branch -M main
git remote add origin https://github.com/KASUTAJANIMI/suitsuahju-automaatika.git
git push -u origin main
```

Kaasas on `.gitignore` ning `.github/workflows/tests.yml`. Viimane käivitab arvutitestid push/pull request korral. Ära lisa enda privaatseid võtmeid ega teiste võrkude paroole. Praegune AP parool on teadlikult dokumenteeritud avalik demoparool.

## Õpetajale näitamiseks

README kirjeldab eesmärki, juhendid ühendusi ja juhtimist, lähtekood teostust ning testileht tegelikke tulemusi. `cad/` sisaldab selle projekti taastatavaid prindipakette. Lisa hiljem soovi korral enda nimi, teiste grupiliikmete nimed, seadme foto ja demo video; tehniline pakett on kasutatav ka nendeta.
