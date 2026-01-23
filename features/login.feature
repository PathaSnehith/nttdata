Feature: Login

@happy
Scenario: Successful login with valid credentials
  Given the user is on the login page
  When the user enters valid credentials
  Then the user should be logged in

Scenario: Login attempt with invalid credentials
  Given the user is on the login page
  When the user enters invalid username or password
  Then an error message should be displayed
