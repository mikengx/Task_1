import pytest
from praktikum.bun import Bun


class TestBun:

    @pytest.mark.parametrize("name, price", [
        ("Пшеничная", 50),
        ("Ржаная", 60),
        ("", 0.0)
    ])
    def test_bun_init(self, name, price):
        bun = Bun(name, price)
        assert bun.name == name and bun.price == price

    def test_get_name(self):
        bun = Bun("Пшеничная", 55.5)
        assert bun.get_name() == "Пшеничная"

    def test_get_price(self):
        bun = Bun("Ржаная", 77.7)
        assert bun.get_price() == 77.7
