import pytest
from selenium import webdriver
import pathlib

target = pathlib.Path("reports/screens")
target.mkdir(parents=True, exist_ok=True)


@pytest.fixture(scope="module")
def driver():

    driver = webdriver.Edge()
    driver.get("https://www.saucedemo.com/")

    yield driver

    driver.quit()


@pytest.hookimpl(
    tryfirst=True,
    hookwrapper=True
)
def pytest_runtest_makereport(
    item,
    call
):

    outcome = yield

    report = outcome.get_result()

    if report.when == "call" and report.failed:

        driver = item.funcargs.get(
            "driver"
        )

        if driver:

            file_name = target / f"{item.name}.png"

            driver.save_screenshot(
                str(file_name)
            )