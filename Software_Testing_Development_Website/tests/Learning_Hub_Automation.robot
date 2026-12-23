*** Settings ***
Documentation     Browser checks for the TestDev Learning Hub.
Library           SeleniumLibrary
Test Setup        Open Learning Hub
Test Teardown     Close All Browsers

*** Variables ***
${BASE_URL}       http://127.0.0.1:5000
${BROWSER}        chrome
${STEP_DELAY}     1 second
${BRAND}          css=.brand
${SEARCH}         css=#search
${CATEGORY_FILTER}    css=#category-filter

*** Test Cases ***
Homepage Shows Learning Topics
    Element Text Should Be    ${BRAND}    Learning Hub
    Sleep    ${STEP_DELAY}
    Element Should Be Visible    xpath=//a[contains(@class,'card')][.//h2[normalize-space()='Software testing foundations']]
    Sleep    ${STEP_DELAY}

Search Finds Matching Topics
    Input Text    ${SEARCH}    Robot Framework
    Sleep    ${STEP_DELAY}
    Wait Until Element Is Visible    xpath=//a[contains(@class,'card')][.//h2[normalize-space()='Robot Framework']]
    Sleep    ${STEP_DELAY}
    ${visible_count}=    Get Element Count    css=.card:not([hidden])
    Sleep    ${STEP_DELAY}
    Should Be Equal As Integers    ${visible_count}    1
    Sleep    ${STEP_DELAY}
    Element Should Not Be Visible    xpath=//a[contains(@class,'card')][.//h2[normalize-space()='Browser automation with Selenium']]
    Sleep    ${STEP_DELAY}

Category Filter Shows Non-Functional Tests
    Select From List By Label    ${CATEGORY_FILTER}    Non-Functional Testing
    Sleep    ${STEP_DELAY}
    Wait Until Element Is Visible    xpath=//a[contains(@class,'card')][.//h2[normalize-space()='Performance, load, and stress testing']]
    Sleep    ${STEP_DELAY}
    Element Should Not Be Visible    xpath=//a[contains(@class,'card')][.//h2[normalize-space()='Software testing foundations']]
    Sleep    ${STEP_DELAY}

Topic Card Opens Its Learning Guide
    Click Element    css=a.card[href="/topics/test-levels"]
    Sleep    ${STEP_DELAY}
    Wait Until Element Is Visible    xpath=//h1[normalize-space()='Test levels']
    Sleep    ${STEP_DELAY}
    Page Should Contain    Distinguish test levels by scope and test object.
    Sleep    ${STEP_DELAY}
    ${resource_url}=    Get Element Attribute    css=.resource    href
    Sleep    ${STEP_DELAY}
    Should Be Equal    ${resource_url}    https://www.istqb.org/certifications/certified-tester-foundation-level
    Sleep    ${STEP_DELAY}

*** Keywords ***
Open Learning Hub
    Open Browser    ${BASE_URL}    ${BROWSER}
    Sleep    ${STEP_DELAY}
    Maximize Browser Window
    Sleep    ${STEP_DELAY}
    Wait Until Element Is Visible    ${BRAND}
    Sleep    ${STEP_DELAY}
