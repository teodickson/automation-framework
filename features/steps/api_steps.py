from behave import given, when, then
import requests

@given('the API endpoint "{path}"')
def step_impl(context, path):
    context.api_url = context.base_url.rstrip('/') + path

@when('I send a GET request')
def step_impl(context):
    context.response = requests.get(context.api_url, timeout=10)

@then('the response status code should be {code:d}')
def step_impl(context, code):
    assert context.response.status_code == code, f"Expected {code} but got {context.response.status_code}"
