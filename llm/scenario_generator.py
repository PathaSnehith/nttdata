def generate_gherkin(requirements: str) -> str:
    """
    Mock LLM function that converts business requirements
    into Gherkin BDD scenarios.
    """

    return """Feature: User Login

  Scenario: Successful login with valid credentials
    Given the user is on the login page
    When the user enters valid username and password
    Then the user should be redirected to the dashboard

  Scenario: Login attempt with invalid credentials
    Given the user is on the login page
    When the user enters invalid username or password
    Then an error message should be displayed
"""


if __name__ == "__main__":
    # Read business requirements
    with open("input/requirements.txt", "r") as f:
        requirements_text = f.read()

    # Generate Gherkin scenarios
    gherkin_output = generate_gherkin(requirements_text)

    # Write scenarios to feature file
    with open("features/login.feature", "w") as f:
        f.write(gherkin_output)

    print("✅ Gherkin scenarios generated successfully")
