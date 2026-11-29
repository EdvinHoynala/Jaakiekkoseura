# Jääkiekkoseura
* Sovelluksessa käyttäjät pystyvät etsimään peliseuraa jääkiekkoon. Ilmoituksessa lukee missä ja milloin pelivuoro on sekä tarvittava pelaajien määrä, jotta pelivuoro voidaan pitää.
* Käyttäjä pystyy luomaan tunnuksen ja kirjautumaan sisään sovellukseen.
* Käyttäjä pystyy lisäämään ilmoituksia ja muokkaamaan ja poistamaan niitä.
* Käyttäjä näkee sovellukseen lisätyt ilmoitukset.
* Käyttäjä pystyy etsimään ilmoituksia sen perusteella, milloin vuoro on.
* Käyttäjäsivu näyttää, montako ilmoitusta käyttäjä on lähettänyt ja listan ilmoituksista.
* Käyttäjä pystyy valitsemaan esimerkiksi seuraavia luokitteluja:
* Pelipaikka: Metro Areena, Veikkaus Areena, Helsingin jäähalli
* Pelaajan taso: aloittelija, keskitaso tai edistynyt
* Käyttäjä pystyy ilmoittautumaan pelivuoroon. Ilmoituksessa näytetään, ketkä käyttäjät ovat ilmoittautuneet.


# Välipalautus 3:

# Jääkiekkoseura – Pelivuoroilmoitukset

Web-sovellus, jossa käyttäjät voivat julkaista ilmoituksia tulevista jääkiekkovuoroista ja ilmoittautua mukaan peleihin.

## Sovelluksen keskeiset toiminnot

* **Käyttäjähallinta:** Käyttäjä voi luoda tunnuksen, kirjautua sisään ja ulos sekä tarkastella omaa ja muiden käyttäjien profiilisivua.
* **Ilmoitukset:** Kirjautunut käyttäjä voi luoda uusia pelivuoroilmoituksia (otsikko, kuvaus, pelaajien vähimmäismäärä 8–20 sekä luokittelut), muokata omia ilmoituksiaan ja poistaa ne.
* **Ilmoittautuminen:** Kirjautunut käyttäjä voi ilmoittautua pelivuoroon joko yksin (`1`) tai yhden kaverin kanssa (`2`). Jokainen käyttäjä voi ilmoittautua yhteen ilmoitukseen vain kerran.
* **Haku ja selaus:** Kaikki käyttäjät voivat selata etusivun ilmoituksia, avata yksittäisen ilmoituksen tiedot ja hakea ilmoituksia hakusanalla.
* **Tietoturva:** Sovelluksessa on estetty SQL-injektiot (parametrisoidut SQL-kyselyt), XSS-aukot (Flaskin sivupohjat ilman `safe`-filtteriä) sekä CSRF-hyökkäykset (`csrf_token`-tarkistus kaikissa kirjautuneen käyttäjän lomakkeissa).

---

## Asennus- ja käynnistysohjeet

1. **Kloonaa repositorio ja siirry projektin kansioon:**
   ```bash
   git clone https://github.com/EdvinHoynala/Jaakiekkoseura
   cd Jaakiekkoseura
   ```


2. **Siirry projektin hakemistoon ja aktivoi virtuaaliympäristö (tarvittaessa):**
   ```bash
   python3 -m venv venv
   source venv/bin/activate
   pip install flask
   ```

3. **Luo tietokanta ja alusta luokittelut:**
   ```bash
   sqlite3 database.db < schema.sql
   sqlite3 database.db < init.sql
   ```
   *(Huom: Jos luokkien `INSERT`-komennot ovat jo `schema.sql`-tiedostossa, pelkkä `sqlite3 database.db < schema.sql` riittää.)*

4. **Varmista `config.py`-tiedosto:**
   Varmista, että projektin juuressa on `config.py`-tiedosto, jossa on määritelty salainen avain:
   ```python
   secret_key = "salainen_avain"
   ```

5. **Käynnistä sovellus:**
   ```bash
   flask run
   ```
   Sovellus avautuu selaimessa osoitteessa `http://127.0.0.1:5000`.

---

## Ohjeet sovelluksen testaamiseen

1. **Tunnuksen luonti ja kirjautuminen:**
   * Siirry rekisteröitymissivulle (`/register`), luo käyttäjätunnus ja kirjaudu sisään (`/login`).
2. **Ilmoituksen luominen:**
   * Klikkaa **Uusi ilmoitus** (`/new_announcement`), täytä otsikko, kuvaus, valitse haluamasi luokat ja syötä pelaajien vähimmäismääräksi luku väliltä `8–20`.
   * Varmista, että ilmoitus ilmestyy etusivulle.
3. **Ilmoittautuminen pelivuoroon:**
   * Avaa luotu ilmoitus klikkaamalla sitä etusivulla (`/page/<id>`).
   * Syötä ilmoittautumiskenttään `1` tai `2` ja paina **Ilmoittaudu**.
   * Varmista, että ilmoittautuminen näkyy sivulla. Kokeile ilmoittautua uudelleen samalla tunnuksella – sovellus estää tuplailmoittautumisen (`403 Forbidden`).
4. **Haku ja käyttäjäsivu:**
   * Testaa ilmoitusten hakua hakusanalla (`/find_announcement`).
   * Klikkaa käyttäjänimeä nähdäksesi käyttäjän profiilisivun ja hänen luomansa ilmoitukset (`/user/<id>`).
5. **Ilmoituksen muokkaus ja poisto:**
   * Avaa oma ilmoitus, valitse muokkaus (`/edit_announcement/<id>`), päivitä tietoja ja tallenna.
   * Testaa lopuksi ilmoituksen poistaminen (`/remove_announcement/<id>`).

   

