import pytest
from praktikum.bun import Bun

class TestBun:
    @pytest.mark.parametrize(
        "name, price",
        [
            ("black bun", 100.0),
            ("white bun", 200.50),
            ("red bun", 0.0),
            ("", -50.0),
            ("Special @ Bun!", 9999.99)
        ]
    )
    def test_bun_initialization_and_getters(self, name, price):
        bun = Bun(name, price)
        assert bun.get_name() == name
        assert bun.get_price() == price