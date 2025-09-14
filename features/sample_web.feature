Feature: Sample web tests
  As a sample
  I want to open the home page and check the title

  Scenario: Open homepage and check title
    Given I open the home page
    Then the page title contains "Example Domain"
