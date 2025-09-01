#  Automatizované testy – Grizly.cz (Playwright + Pytest)

Tento repozitář obsahuje sadu automatizovaných end-to-end testů pro webovou stránku www.grizly.cz , vytvořených pomocí **Playwrightu** a **Pytestu**.


##  Obsah repozitáře

-  conftest.py # Nastavení testovacího prostředí
-  pytest.ini # Konfigurace pro spouštění testů s Playwrightem
-  test_grizly.py # Hlavní testovací soubor
-  vysledek_testu.txt # Soubor s přehledem výsledků testů
-  pycache/ # Automaticky generovaná cache
- .pytest_cache/ # Dočasná data Pytestu


##  Spuštění testů

```bash
pytest test_grizly.py

Testy běží v prohlížeči Chromium, s aktivním zpomalením a zobrazením okna (nastaveno v pytest.ini)

Testovací report
Soubor vysledek_testu.txt obsahuje přehled výsledků, včetně data, jména testera a jednotlivých testovacích případů.

Pokryté scénáře:

Otevření menu a výběr podkategorie

Ověření zobrazení konkrétního podmenu

Testování odkazu na Facebook

Interakce s cookies lištou

Ověření titulku stránky