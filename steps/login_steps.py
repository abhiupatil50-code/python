from behave import given, when, then
from pages.login_page import SamplePage


@given("I launch the sample site")
def step_impl(context):
    context.driver.get("https://artoftesting.com/samplesiteforselenium")
    context.page = SamplePage(context.driver)


@when("I enter text in the name field")
def step_impl(context):
    context.page.enter_name("entering the text")


@when("I click the submit button")
def step_impl(context):
    context.page.click_submit()


@when("I double click the button to trigger alert")
def step_impl(context):
    context.page.double_click_button()


@then("I handle the alert and continue")
def step_impl(context):
    context.page.handle_alert()


@then("I select the male radio button")
def step_impl(context):
    context.page.select_male()
