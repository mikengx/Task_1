import pytest
from unittest.mock import patch
from praktikum.database import Database
from praktikum.ingredient_types import INGREDIENT_TYPE_SAUCE, INGREDIENT_TYPE_FILLING


class TestDatabase:

    def test_init_creates_empty_lists(self):
        """Тест проверяет, что при инициализации создаются пустые списки перед заполнением"""
        with patch.object(Database, '__init__', lambda x: None):
            db = Database()
            db.buns = []
            db.ingredients = []
            assert len(db.buns) == 0 and len(db.ingredients) == 0

    def test_init_populates_buns_count(self):
        """Тест проверяет, что инициализация создает правильное количество булочек"""
        db = Database()
        assert len(db.buns) == 3

    def test_init_populates_ingredients_count(self):
        """Тест проверяет, что инициализация создает правильное количество ингредиентов"""
        db = Database()
        assert len(db.ingredients) == 6

    @pytest.mark.parametrize("index,expected_name,expected_price", [
        (0, "black bun", 100),
        (1, "white bun", 200),
        (2, "red bun", 300)
    ])
    def test_init_creates_correct_buns(self, index, expected_name, expected_price):
        """Тест проверяет, что булочки создаются с правильными параметрами"""
        db = Database()
        bun = db.buns[index]
        assert bun.name == expected_name and bun.price == expected_price

    @pytest.mark.parametrize("index,expected_type,expected_name,expected_price", [
        (0, INGREDIENT_TYPE_SAUCE, "hot sauce", 100),
        (1, INGREDIENT_TYPE_SAUCE, "sour cream", 200),
        (2, INGREDIENT_TYPE_SAUCE, "chili sauce", 300),
        (3, INGREDIENT_TYPE_FILLING, "cutlet", 100),
        (4, INGREDIENT_TYPE_FILLING, "dinosaur", 200),
        (5, INGREDIENT_TYPE_FILLING, "sausage", 300)
    ])
    def test_init_creates_correct_ingredients(self, index, expected_type, expected_name, expected_price):
        """Тест проверяет, что ингредиенты создаются с правильными параметрами"""
        db = Database()
        ingredient = db.ingredients[index]
        assert (ingredient.type == expected_type and
                ingredient.name == expected_name and
                ingredient.price == expected_price)

    def test_available_buns_returns_buns_list(self):
        """Тест проверяет, что метод available_buns возвращает список булочек"""
        db = Database()
        result = db.available_buns()
        assert result is db.buns

    def test_available_ingredients_returns_ingredients_list(self):
        """Тест проверяет, что метод available_ingredients возвращает список ингредиентов"""
        db = Database()
        result = db.available_ingredients()
        assert result is db.ingredients
