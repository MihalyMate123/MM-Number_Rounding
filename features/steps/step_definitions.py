from behave import given, when, then
from src.number_rounding import round_number

@given('the number is "{szam:g}"')
def step_given_number(context,szam):
    context.szam = szam

@given('the decimel is "{tizedes:d}"')
def step_given_decimel(context,tizedes):
    context.tizedes = tizedes

@when('I round the number')
def step_when_rounding_number(context):
    context.result = round_number(context.szam,context.tizedes)

@then('the result should be "{answer:g}"')
def step_then_result(context,answer):
    assert context.result == answer, f"Expected result: {answer}, de a kapott érték: {context.result}"