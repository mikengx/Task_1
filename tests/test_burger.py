from praktikum.bun import Bun
from praktikum.burger import Burger
from praktikum.ingredient import Ingredient
from praktikum.ingredient_types import INGREDIENT_TYPE_FILLING, INGREDIENT_TYPE_SAUCE


class TestBurger:

    def test_set_buns(self):
        burger = Burger()
        bun = Bun("Пшеничная", 12.3)
        burger.set_buns(bun)
        assert burger.bun == bun

    def test_add_ingredient(self):
        burger = Burger()
        ingredient = Ingredient(INGREDIENT_TYPE_FILLING, "Огурец", 45.6)
        burger.add_ingredient(ingredient)
        assert ingredient in burger.ingredients

    def test_remove_ingredient(self):
        burger = Burger()
        ingredient = Ingredient(INGREDIENT_TYPE_FILLING, "Огурец", 45.6)
        burger.add_ingredient(ingredient)
        burger.remove_ingredient(0)
        assert len(burger.ingredients) == 0

    def test_move_ingredient(self):
        burger = Burger()
        ingredient_filling = Ingredient(
            INGREDIENT_TYPE_FILLING, "Огурец", 45.6)
        ingredient_sauce = Ingredient(INGREDIENT_TYPE_SAUCE, "Чесночный", 56.7)
        burger.add_ingredient(ingredient_filling)  # [0]
        burger.add_ingredient(ingredient_sauce)  # [1]
        burger.move_ingredient(0, 1)
        assert burger.ingredients[0] == ingredient_sauce

    def test_get_price(self):
        burger = Burger()
        bun = Bun("Пшеничная", 12.3)
        ingredient_filling = Ingredient(
            INGREDIENT_TYPE_FILLING, "Огурец", 45.6)
        ingredient_sauce = Ingredient(INGREDIENT_TYPE_SAUCE, "Чесночный", 56.7)
        burger.set_buns(bun)
        burger.add_ingredient(ingredient_filling)
        burger.add_ingredient(ingredient_sauce)
        assert burger.get_price() == 126.9

    def test_get_receipt(self):
        burger = Burger()
        bun = Bun("Пшеничная", 12.3)
        ingredient_filling = Ingredient(
            INGREDIENT_TYPE_FILLING, "Огурец", 45.6)
        ingredient_sauce = Ingredient(INGREDIENT_TYPE_SAUCE, "Чесночный", 56.7)
        burger.set_buns(bun)
        burger.add_ingredient(ingredient_filling)
        burger.add_ingredient(ingredient_sauce)
        expected_receipt = (
            "(==== Пшеничная ====)\n"
            "= filling Огурец =\n"
            "= sauce Чесночный =\n"
            "(==== Пшеничная ====)\n\n"
            "Price: 126.9"
        )
        assert burger.get_receipt() == expected_receipt
