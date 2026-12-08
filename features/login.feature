@ui
@smoke

Feature: Login en SauceDemo

  Como usuario registrado
  Quiero iniciar sesión
  Para acceder al inventario

  Scenario: Login exitoso

    Given estoy en la página de login

    When ingreso usuario "standard_user"
    And clave "secret_sauce"

    Then la URL contiene "inventory.html"