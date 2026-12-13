# Robot Framework E2E-testit (Exercise Progress Tracker)

Selaintason end-to-end-testiautomaatio toteutettuna Robot Frameworkilla ja SeleniumLibrary-kirjastolla.

## Testitapaukset (exercise_tracker_tests.robot)
1. Test 1 - Kirjautuminen ja uloskirjautuminen: Varmistaa sisäänkirjautumisen ympäristömuuttujilla (EPT_USER, EPT_PASS), Kojelaudan avautumisen sekä uloskirjautumisen.
2. Test 2 - Välilehtien ja analytiikkanäkymän toiminta: Tarkistaa Edistyminen (Progress)- ja AI-valmentaja (Insights) -näkymien avautumisen.
3. Test 3 - Uuden harjoitussession luonti: Luo uuden harjoitussession lomakkeelta ja varmistaa sen näkymisen Harjoitussessiot-listauksessa.

## Käynnistys ja ajo

    python -m venv tests/robot/.venv
    source tests/robot/.venv/Scripts/activate
    pip install -r tests/robot/requirements.txt

    export EPT_USER="user@example.com"
    export EPT_PASS="oma_salasana"
    robot -d tests/robot/results tests/robot/exercise_tracker_tests.robot
