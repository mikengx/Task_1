import pytest
from praktikum.ingredient import Ingredient
from praktikum.ingredient_types import INGREDIENT_TYPE_FILLING, INGREDIENT_TYPE_SAUCE


class TestIngredient:

    def test_get_price(self):
        ingredient = Ingredient(INGREDIENT_TYPE_FILLING, "Томат", 78.9)
        assert ingredient.get_price() == 78.9

    def test_get_name(self):
        ingredient = Ingredient(INGREDIENT_TYPE_FILLING, "Томат", 78.9)
        assert ingredient.get_name() == "Томат"

    @pytest.mark.parametrize("ing_type, name, price", [(INGREDIENT_TYPE_FILLING, "Томат", 78.9), (INGREDIENT_TYPE_SAUCE, "Майонез", 50.0)])
    def test_get_type(self, ing_type, name, price):
        ingredient = Ingredient(ing_type, name, price)
        assert ingredient.get_type() == ing_type
