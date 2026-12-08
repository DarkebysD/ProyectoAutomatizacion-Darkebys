from behave import given, when, then
from pages.login_pages import LoginPage

@given(
    "estoy en la página de login"
)
def step_login_pages(context):

    context.driver.get(
        "https://www.saucedemo.com/"
    )

    context.login_pages = LoginPage(
        context.driver
    )

@when(
    'ingreso usuario "{usuario}"'
)
def step_usuario(
    context,
    usuario
):

    context.usuario = usuario


@when(
    'clave "{clave}"'
)
def step_clave(
    context,
    clave
):

    context.login_pages.login(
        context.usuario,
        clave
    )

@then(
    'la URL contiene "{texto}"'
)
def step_validar_url(
    context,
    texto
):

    assert texto in \
        context.driver.current_url
