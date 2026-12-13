# Jääkiekkoseura – Vuoro- ja harjoitusilmoitussovellus

Verkkosovellus jääkiekkoseuran jäävuorojen, harjoitusten ja pelien ilmoittamiseen sekä niihin ilmoittautumiseen. Sovellus on toteutettu Pythonilla, Flask-kehyksellä ja SQLite-tietokannalla.

## Sovelluksen toiminnot

* **Käyttäjätunnukset ja kirjautuminen:** Käyttäjä voi luoda tunnuksen, kirjautua sisään ja kirjautua ulos.
* **Ilmoitusten hallinta:** Kirjautunut käyttäjä voi luoda uusia vuoroilmoituksia, muokata omia ilmoituksiaan ja poistaa niitä. Ilmoitukseen määritellään otsikko, kuvaus sekä tarvittava pelaajien vähimmäismäärä (8–20).
* **Luokittelut:** Ilmoituksiin voi liittää valmiita luokitteluja (esim. sijainti ja pelitaso).
* **Ilmoittautuminen vuoroille:** Kirjautunut käyttäjä voi ilmoittautua ilmoitettuun vuoroon (1 tai 2 pelaajaa) ja tarkastella muiden ilmoittautumisia ilmoituksen sivulla.
* **Haku:** Käyttäjä voi etsiä ilmoituksia hakusanalla otsikon ja kuvauksen perusteella.
* **Kuvien liittäminen:** Ilmoituksen tekijä voi lisätä ilmoitukseen PNG-muotoisia kuvia (enintään 100 kt) ja poistaa niitä.
* **Käyttäjäsivut:** Jokaisella käyttäjällä on oma profiilisivu, josta näkee käyttäjän luomat ilmoitukset.

## Asennus ja käynnistys

1. Kloonaa repositorio tai siirry projektin juurikansioon.

2. Luo virtuaaliympäristö ja aktivoi se:
   ```bash
   python3 -m venv venv
   source venv/bin/activate
   ```

3. Asenna tarvittavat riippuvuudet (Flask):
   ```bash
   pip install flask
   ```

4. Alusta SQLite-tietokanta luomalla `database.db` skeematiedostosta (ja mahdolliset alkudatat/luokittelut):
   ```bash
   sqlite3 database.db < schema.sql
   ```
   *(Jos projektissa on erillinen `init.sql`-tiedosto luokitteluille, aja myös `sqlite3 database.db < init.sql`.)*

5. Käynnistä sovellus:
   ```bash
   flask run
   ```

6. Avaa sovellus selaimessa osoitteessa `http://127.0.0.1:5000`.

## Sovelluksen testaaminen

Sovelluksen perustoiminnot voi testata selaimessa seuraavasti:

1. **Tunnuksen luonti ja kirjautuminen:**
   * Valitse ylävalikosta **Luo tunnus**, syötä käyttäjätunnus ja salasana (vähintään 4 merkkiä) ja luo tunnus.
   * Kirjaudu sisään kohdasta **Kirjaudu sisään**.

2. **Ilmoituksen luonti, muokkaus ja kuvat:**
   * Valitse **Uusi ilmoitus**, täytä otsikko, kuvaus, pelaajien vähimmäismäärä (8–20) sekä luokittelut ja paina **Luo ilmoitus**.
   * Avaa luotu ilmoitus etusivulta ja testaa linkkejä **Muokkaa ilmoitusta**, **Kuvat** (PNG-kuvan lisäys ja poisto) sekä **Poista ilmoitus**.

3. **Ilmoittautuminen ja haku:**
   * Luo toinen käyttäjätunnus tai avaa olemassa oleva ilmoitus, syötä ilmoittautumismääräksi `1` tai `2` ja paina **Ilmoitaudu**.
   * Valitse ylävalikosta **Etsi ilmoitus** ja hae ilmoituksia hakusanalla.

4. **Koodin laadun tarkistus (Pylint):**
   ```bash
   pylint *.py
   ```

   

