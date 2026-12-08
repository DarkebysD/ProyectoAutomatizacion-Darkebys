import pytest_check as check

def test_soft_asserts():

    check.equal(1, 2)

    check.is_true(False)

    check.is_in(
        "id",
        {}
    )