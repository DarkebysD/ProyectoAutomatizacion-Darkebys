from selenium import webdriver


def before_all(context):

    context.driver = webdriver.Edge()

    context.driver.implicitly_wait(5)


def after_all(context):

    if hasattr(
        context,
        "driver"
    ):

        context.driver.quit()