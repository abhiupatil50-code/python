Feature: Sample Site Form Submission

  Scenario: Fill form and handle double click alert
    Given I launch the sample site
    When I enter text in the name field
    And I click the submit button
    And I double click the button to trigger alert
    Then I handle the alert and continue
    And I select the male radio button
