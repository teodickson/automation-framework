Feature: Sample API tests
  Scenario: GET example API returns 200
    Given the API endpoint "/"
    When I send a GET request
    Then the response status code should be 200
