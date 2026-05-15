import pytest
from praktikum.bun import Bun


@pytest.mark.parametrize("name, price",
    [
        ("fluor bun", 988),
        ("krator bun", 1255)
    ]
)

def test_bun_attributes(name, price):
    bun = Bun(name, price)

    assert bun.get_name() == name
    assert bun.get_price() == price
    