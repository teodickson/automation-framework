from behave import given, when, then
from pages.home_page import HomePage
import time

@given('I open the home page')
def step_impl(context):
    context.driver.get(context.base_url)
    context.home = HomePage(context.driver)

@then('the page title contains "{text}"')
def step_impl(context, text):
    title = context.driver.title
    assert text in title, f"Expected '{text}' in title '{title}'"
