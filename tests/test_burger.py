from unittest.mock import Mock
from praktikum.burger import Burger
from praktikum.bun import Bun
from praktikum.ingredient import Ingredient
from praktikum.ingredient_types import (INGREDIENT_TYPE_SAUCE,INGREDIENT_TYPE_FILLING)


def test_set_buns():
    burger = Burger()
    bun = Bun("fluor bun", 988)
    burger.set_buns(bun)

    assert burger.bun == bun


def test_add_ingredient():
    burger = Burger()
    ingredient = Ingredient(
        INGREDIENT_TYPE_SAUCE,
        "spicy",
        90
    )
    burger.add_ingredient(ingredient)

    assert ingredient in burger.ingredients


def test_remove_ingredient():
    burger = Burger()
    ingredient = Ingredient(
        INGREDIENT_TYPE_FILLING,
        "cheese",
        200
    )
    burger.add_ingredient(ingredient)
    burger.remove_ingredient(0)

    assert len(burger.ingredients) == 0


def test_move_ingredient():
    burger = Burger()
    ingredient_1 = Ingredient(INGREDIENT_TYPE_SAUCE,"spicy",90)
    ingredient_2 = Ingredient(INGREDIENT_TYPE_FILLING,"cheese",200)

    burger.add_ingredient(ingredient_1)
    burger.add_ingredient(ingredient_2)
    burger.move_ingredient(0, 1)

    assert burger.ingredients[1] == ingredient_1


def test_get_price_with_mock():
    burger = Burger()
    bun = Mock()
    bun.get_price.return_value = 988

    ingredient = Mock()
    ingredient.get_price.return_value = 200

    burger.set_buns(bun)
    burger.add_ingredient(ingredient)

    expected_price = 2176

    assert burger.get_price() == expected_price


def test_get_receipt():
    burger = Burger()
    bun = Bun("fluor bun", 988)

    ingredient = Ingredient(INGREDIENT_TYPE_SAUCE,"spicy",90)

    burger.set_buns(bun)
    burger.add_ingredient(ingredient)

    receipt = burger.get_receipt()
    expected_receipt = ("(==== fluor bun ====)\n""= sauce spicy =\n""(==== fluor bun ====)\n\n""Price: 2066")

    assert receipt == expected_receipt
    