@ui
@regression

Feature: Carrito de compras

  Background:

    Given estoy logueado como "standard_user"
    And clave "secret_sauce"

  Scenario: Agregar producto al carrito

    When agrego "Sauce Labs Backpack" al carrito

    Then el contador del carrito muestra "1"