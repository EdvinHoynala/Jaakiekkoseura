Pylint-raportti
Pylint antaa seuraavan raportin sovelluksen lopullisesta versiosta:

(venv) edvin@Edvin:/mnt/c/Users/edvin/jaakiekkoseura$ pylint *.py

--------------------------------------------------------------------
Your code has been rated at 10.00/10 (previous run: 10.00/10, +0.00)

Sovelluksen lopullisesta versiosta ei jäänyt yhtään Pylint-ilmoitusta korjaamatta. Kehitystyön alussa Pylint antoi sovelluksesta kuitenkin seuraavan pitkän raportin, jonka pohjalta kaikki koodin puutteet käytiin läpi ja korjattiin:

************* Module announcements
announcements.py:18:0: C0301: Line too long (103/100) (line-too-long)
announcements.py:91:0: C0301: Line too long (153/100) (line-too-long)
announcements.py:129:0: C0305: Trailing newlines (trailing-newlines)
announcements.py:1:0: C0114: Missing module docstring (missing-module-docstring)
announcements.py:4:0: C0116: Missing function or method docstring (missing-function-docstring)
announcements.py:17:0: C0116: Missing function or method docstring (missing-function-docstring)
announcements.py:17:41: C2401: Argument name "vähimmäismäärä" contains a non-ASCII character, consider renaming it. (non-ascii-name)
announcements.py:24:8: R1704: Redefining argument with the local name 'title' (redefined-argument-from-local)
announcements.py:30:0: C0116: Missing function or method docstring (missing-function-docstring)
announcements.py:35:0: C0116: Missing function or method docstring (missing-function-docstring)
announcements.py:43:0: C0116: Missing function or method docstring (missing-function-docstring)
announcements.py:48:0: C0116: Missing function or method docstring (missing-function-docstring)
announcements.py:53:0: C0116: Missing function or method docstring (missing-function-docstring)
announcements.py:59:0: C0116: Missing function or method docstring (missing-function-docstring)
announcements.py:64:0: C0116: Missing function or method docstring (missing-function-docstring)
announcements.py:70:0: C0116: Missing function or method docstring (missing-function-docstring)
announcements.py:75:0: C0116: Missing function or method docstring (missing-function-docstring)
announcements.py:85:0: C0116: Missing function or method docstring (missing-function-docstring)
announcements.py:90:0: C0116: Missing function or method docstring (missing-function-docstring)
announcements.py:98:0: C0116: Missing function or method docstring (missing-function-docstring)
announcements.py:98:61: C2401: Argument name "vähimmäismäärä" contains a non-ASCII character, consider renaming it. (non-ascii-name)
announcements.py:107:8: R1704: Redefining argument with the local name 'title' (redefined-argument-from-local)
announcements.py:111:0: C0116: Missing function or method docstring (missing-function-docstring)
announcements.py:122:0: C0116: Missing function or method docstring (missing-function-docstring)
************* Module app
app.py:178:0: C0301: Line too long (103/100) (line-too-long)
app.py:184:0: C0301: Line too long (106/100) (line-too-long)
app.py:268:0: C0301: Line too long (103/100) (line-too-long)
app.py:315:0: C0301: Line too long (105/100) (line-too-long)
app.py:365:0: C0304: Final newline missing (missing-final-newline)
app.py:1:0: C0114: Missing module docstring (missing-module-docstring)
app.py:18:0: C0116: Missing function or method docstring (missing-function-docstring)
app.py:23:0: C0116: Missing function or method docstring (missing-function-docstring)
app.py:30:0: C0116: Missing function or method docstring (missing-function-docstring)
app.py:37:0: C0116: Missing function or method docstring (missing-function-docstring)
app.py:43:0: C0116: Missing function or method docstring (missing-function-docstring)
app.py:52:0: C0116: Missing function or method docstring (missing-function-docstring)
app.py:59:0: C0116: Missing function or method docstring (missing-function-docstring)
app.py:80:0: C0116: Missing function or method docstring (missing-function-docstring)
app.py:91:0: C0116: Missing function or method docstring (missing-function-docstring)
app.py:105:0: C0116: Missing function or method docstring (missing-function-docstring)
app.py:129:0: C0116: Missing function or method docstring (missing-function-docstring)
app.py:147:0: C0116: Missing function or method docstring (missing-function-docstring)
app.py:154:0: C0116: Missing function or method docstring (missing-function-docstring)
app.py:168:4: C2401: Variable name "vähimmäismäärä" contains a non-ASCII character, consider renaming it. (non-ascii-name)
app.py:190:0: C0116: Missing function or method docstring (missing-function-docstring)
app.py:215:0: C0116: Missing function or method docstring (missing-function-docstring)
app.py:237:0: C0116: Missing function or method docstring (missing-function-docstring)
app.py:258:4: C2401: Variable name "vähimmäismäärä" contains a non-ASCII character, consider renaming it. (non-ascii-name)
app.py:279:0: C0116: Missing function or method docstring (missing-function-docstring)
app.py:299:0: C0116: Missing function or method docstring (missing-function-docstring)
app.py:306:0: C0116: Missing function or method docstring (missing-function-docstring)
app.py:335:0: C0116: Missing function or method docstring (missing-function-docstring)
app.py:362:0: C0116: Missing function or method docstring (missing-function-docstring)
app.py:3:0: W0611: Unused import sqlite3 (unused-import)
app.py:10:0: W0611: Unused import db (unused-import)
************* Module config
config.py:1:0: C0304: Final newline missing (missing-final-newline)
config.py:1:0: C0114: Missing module docstring (missing-module-docstring)
config.py:1:0: C0103: Constant name "secret_key" doesn't conform to UPPER_CASE naming style (invalid-name)
************* Module db
db.py:18:27: C0303: Trailing whitespace (trailing-whitespace)
db.py:19:0: C0303: Trailing whitespace (trailing-whitespace)
db.py:24:0: C0304: Final newline missing (missing-final-newline)
db.py:1:0: C0114: Missing module docstring (missing-module-docstring)
db.py:4:0: C0116: Missing function or method docstring (missing-function-docstring)
db.py:10:0: C0116: Missing function or method docstring (missing-function-docstring)
db.py:10:0: W0102: Dangerous default value [] as argument (dangerous-default-value)
db.py:17:0: C0116: Missing function or method docstring (missing-function-docstring)
db.py:20:0: C0116: Missing function or method docstring (missing-function-docstring)
db.py:20:0: W0102: Dangerous default value [] as argument (dangerous-default-value)
************* Module users
users.py:32:0: C0304: Final newline missing (missing-final-newline)
users.py:1:0: C0114: Missing module docstring (missing-module-docstring)
users.py:6:0: C0116: Missing function or method docstring (missing-function-docstring)
users.py:12:0: C0116: Missing function or method docstring (missing-function-docstring)
users.py:22:0: C0116: Missing function or method docstring (missing-function-docstring)

-----------------------------------
Your code has been rated at 8.03/10

Käydään seuraavaksi läpi tarkemmin alkuperäisen raportin sisältö ja perustellaan, miten kyseiset asiat korjattiin sovelluksessa lopulliseen 10.00/10-tulokseen pääsemiseksi.

Docstring-ilmoitukset
Suuri osa raportin ilmoituksista oli seuraavan tyyppisiä ilmoituksia:

announcements.py:1:0: C0114: Missing module docstring (missing-module-docstring)
app.py:18:0: C0116: Missing function or method docstring (missing-function-docstring)
Nämä ilmoitukset tarkoittavat, että moduuleissa ja funktioissa ei ollut docstring-kommentteja. Kaikkiin moduuleihin ja funktioihin lisättiin selkeät englanninkieliset docstring-kuvaukset.

Muuttujien ja vakioiden nimeäminen
Raportissa oli seuraavat ilmoitukset liittyen muuttujien ja vakioiden nimiin:

announcements.py:17:41: C2401: Argument name "vähimmäismäärä" contains a non-ASCII character, consider renaming it. (non-ascii-name)
announcements.py:24:8: R1704: Redefining argument with the local name 'title' (redefined-argument-from-local)
config.py:1:0: C0103: Constant name "secret_key" doesn't conform to UPPER_CASE naming style (invalid-name)
Suomenkielinen muuttujanimi "vähimmäismäärä" muutettiin englanninkieliseksi muotoon min_players, jotta kaikki muuttujat noudattavat englanninkielistä ja ASCII-yhteensopivaa nimeämistapaa. Lisäksi paikallisten muuttujien päällekkäiset nimet erotettiin toisistaan ja vakio muutettiin isoilla kirjaimilla kirjoitettuun muotoon SECRET_KEY.

Liian pitkät rivit ja tyhjät merkit
Raportissa oli seuraavia muotoiluun liittyviä ilmoituksia:

app.py:178:0: C0301: Line too long (103/100) (line-too-long)
db.py:18:27: C0303: Trailing whitespace (trailing-whitespace)
users.py:32:0: C0304: Final newline missing (missing-final-newline)
Yli 100 merkin pituiset rivit jaettiin useammalle riville, rivien lopun ylimääräiset välilyönnit poistettiin ja kaikkien tiedostojen loppuun lisättiin täsmälleen yksi tyhjä rivinvaihto.

Käyttämättömät import-komennot ja tarpeeton koodi
Raportissa oli seuraavat ilmoitukset liittyen tarpeettomiin import-komentoihin:

app.py:3:0: W0611: Unused import sqlite3 (unused-import)
app.py:10:0: W0611: Unused import db (unused-import)
Käyttämättömät import-rivit poistettiin tiedostosta. Myöhemmällä kierroksella ilmennyt R1721-ilmoitus korjattiin vaihtamalla sanakirjakomprehensio suoraan dict()-kutsuun.

Vaarallinen oletusarvo
Raportissa oli seuraavat ilmoitukset liittyen vaaralliseen oletusarvoon:

db.py:10:0: W0102: Dangerous default value [] as argument (dangerous-default-value)
db.py:20:0: W0102: Dangerous default value [] as argument (dangerous-default-value)
Esimerkiksi ensimmäinen ilmoitus koski seuraavaa funktiota:

def execute(sql, params=[]):
    con = get_connection()
    result = con.execute(sql, params)
    con.commit()
    g.last_insert_id = result.lastrowid
    con.close()
Tässä parametrin oletusarvo [] oli tyhjä lista, mikä voi aiheuttaa jaetun listan muuttumisen kutsujen välillä. Tämä korjattiin vaihtamalla oletusarvoksi None ja alustamalla lista vasta funktion sisällä:

def execute(sql, params=None):
    if params is None:
        params = []
        