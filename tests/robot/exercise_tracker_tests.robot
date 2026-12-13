*** Settings ***
Documentation     Harjoitustyö 3: Exercise Progress Tracker -testiautomaatio
Library           SeleniumLibrary
Suite Setup       Open Browser To Login Page
Suite Teardown    Close All Browsers

*** Variables ***
${URL}            http://localhost:5173
${BROWSER}        chrome

*** Test Cases ***
Test 1 Kirjautuminen Ja Uloskirjautuminen
    [Documentation]    Testaa sisään- ja uloskirjautumisen käyttöliittymän kautta
    Login With Env Credentials
    Wait Until Page Contains    Kojelauta (Dashboard)    timeout=10s
    Capture Page Screenshot     01_kojelauta_kirjautuneena.png
    Click Button                xpath=//button[contains(text(), 'Kirjaudu ulos')]
    Wait Until Page Contains    Kirjaudu sisään    timeout=10s
    Capture Page Screenshot     01b_kirjauduttu_ulos.png

Test 2 Valilehtien Ja Analytiikkanakyman Toiminta
    [Documentation]    Tarkistaa Edistyminen- ja AI-valmentaja-välilehtien avautumisen
    Login With Env Credentials
    Click Element               xpath=//*[contains(text(), 'Edistyminen (Progress)')]
    Wait Until Page Contains    Edistyminen ja analytiikka    timeout=10s
    Capture Page Screenshot     02_edistyminen_nakyma.png
    Click Element               xpath=//*[contains(text(), 'AI-valmentaja (Insights)')]
    Wait Until Page Contains    Luo AI-analyysi    timeout=10s
    Capture Page Screenshot     02b_ai_valmentaja.png
    Click Button                xpath=//button[contains(text(), 'Kirjaudu ulos')]

Test 3 Uuden Harjoitussession Luonti
    [Documentation]    Luo uuden harjoitussession ja varmistaa sen näkymisen Harjoitussessiot-listalla
    Login With Env Credentials
    Click Button                xpath=//button[contains(text(), 'Luo uusi sessio')]
    Wait Until Page Contains    Harjoituksen nimi    timeout=10s
    Input Text                  xpath=//input[@type='text']    Robot Automaatiotesti
    Click Button                xpath=//button[@type='submit']
    Click Element               xpath=//*[contains(text(), 'Harjoitussessiot')]
    Wait Until Page Contains    Robot Automaatiotesti    timeout=10s
    Capture Page Screenshot     03_luotu_sessio.png

*** Keywords ***
Open Browser To Login Page
    Open Browser    ${URL}    ${BROWSER}    options=add_argument("--incognito"); add_argument("--disable-features=PasswordLeakDetection")
    Maximize Browser Window
    Set Selenium Speed    0.3 seconds

Login With Env Credentials
    Go To                       ${URL}
    Wait Until Page Contains    Kirjaudu sisään    timeout=10s
    Input Text                  xpath=//input[@type='email']       %{EPT_USER}
    Input Password              xpath=//input[@type='password']    %{EPT_PASS}
    Click Button                xpath=//button[contains(text(), 'Kirjaudu')]
