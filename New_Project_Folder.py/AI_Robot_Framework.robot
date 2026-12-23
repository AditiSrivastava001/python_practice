*** Settings ***
Documentation     Logs in, sorts by price, and adds the second-last product to the cart.
Library           SeleniumLibrary
Suite Setup       Open SauceDemo
Suite Teardown    Close All Browsers
Test Setup        Return To Login Page

*** Variables ***
${BASE_URL}                     https://www.saucedemo.com/
${BROWSER}                      chrome
${STEP_DELAY}                   1 second
${STANDARD_USER}                standard_user
${PASSWORD}                     secret_sauce
${USERNAME_FIELD}               id=user-name
${PASSWORD_FIELD}               id=password
${LOGIN_BUTTON}                 id=login-button
${INVENTORY_LIST}               css=.inventory_list
${SORT_DROPDOWN}                css=select[aria-label="Sort products"]
${SECOND_LAST_PRODUCT_NAME}     css=.inventory_list .inventory_item:nth-last-child(2) .inventory_item_name
${SECOND_LAST_PRODUCT_BUTTON}   css=.inventory_list .inventory_item:nth-last-child(2) button
${CART_BADGE}                   css=.shopping_cart_badge

*** Test Cases ***
Sort By Price And Add Second Last Product To Cart
    Input Text    ${USERNAME_FIELD}    ${STANDARD_USER}
    Sleep    ${STEP_DELAY}
    Input Password    ${PASSWORD_FIELD}    ${PASSWORD}
    Sleep    ${STEP_DELAY}
    Click Button    ${LOGIN_BUTTON}
    Sleep    ${STEP_DELAY}
    Wait Until Element Is Visible    ${INVENTORY_LIST}
    Sleep    ${STEP_DELAY}
    Select From List By Label    ${SORT_DROPDOWN}    Price (low to high)
    Sleep    ${STEP_DELAY}
    ${selected_sort}=    Get Selected List Label    ${SORT_DROPDOWN}
    Sleep    ${STEP_DELAY}
    Should Be Equal    ${selected_sort}    Price (low to high)
    Sleep    ${STEP_DELAY}
    Scroll Element Into View    ${SECOND_LAST_PRODUCT_BUTTON}
    Sleep    ${STEP_DELAY}
    Click Button    ${SECOND_LAST_PRODUCT_BUTTON}
    Sleep    ${STEP_DELAY}
    Wait Until Element Is Visible    ${CART_BADGE}
    Sleep    ${STEP_DELAY}
    Element Text Should Be    ${CART_BADGE}    1
    Sleep    ${STEP_DELAY}

*** Keywords ***
Open SauceDemo
    Open Browser    ${BASE_URL}    ${BROWSER}
    Sleep    ${STEP_DELAY}
    Maximize Browser Window
    Sleep    ${STEP_DELAY}

Return To Login Page
    Go To    ${BASE_URL}
    Sleep    ${STEP_DELAY}
    Wait Until Element Is Visible    ${LOGIN_BUTTON}
    Sleep    ${STEP_DELAY}
