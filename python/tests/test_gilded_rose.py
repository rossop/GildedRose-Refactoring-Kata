# -*- coding: utf-8 -*-
import pytest

from gilded_rose import Item, GildedRose, CONJURED


@pytest.mark.parametrize("sell_in, initial_quality, expected_sell_in, expected_quality",[
    (3, 6, 2, 4),   # Normal degradation (-2)
    (0, 6, -1, 2),  # Expired degradation (-4)
    (5, 1, 4, 0),   # Quality never drops below 0 (clamped from -2)
    (-1, 3, -2, 0), # Expired boundary (clamped from -4)
])
def test_conjured_item_degradation(sell_in, initial_quality, expected_sell_in, expected_quality):
    items = [Item(CONJURED, sell_in, initial_quality)]
    gilded_rose = GildedRose(items)
    gilded_rose.update_quality()

    assert items[0].sell_in == expected_sell_in
    assert items[0].quality == expected_quality


def test_foo():
    items = [Item("foo", 0, 0)]
    gilded_rose = GildedRose(items)
    gilded_rose.update_quality()
    assert "foo" == items[0].name


from gilded_rose import AgedBrieUpdater # Import AgedBrieUpdater


@pytest.mark.parametrize(
    "initial_sell_in, initial_quality, expected_sell_in, expected_quality",
    [
        # Aged Brie increases quality by 1 normally
        (10, 20, 9, 21),
        (2, 0, 1, 1),
        # Quality increases by 2 after sell_in date
        (0, 20, -1, 22),
        (-1, 20, -2, 22),
        # Quality never goes above 50
        (10, 49, 9, 50),
        (0, 49, -1, 50), # Max quality even with double increase
        (10, 50, 9, 50),
        (0, 50, -1, 50),
    ]
)
def test_aged_brie_updates_quality_and_sell_in(
    initial_sell_in, initial_quality, expected_sell_in, expected_quality, default_rules
):
    item = Item("Aged Brie", initial_sell_in, initial_quality)
    updater = AgedBrieUpdater(default_rules)

    updater.update(item)

    assert item.sell_in == expected_sell_in
    assert item.quality == expected_quality


from gilded_rose import NormalUpdater # Import NormalUpdater

@pytest.mark.parametrize(
    "initial_sell_in, initial_quality, expected_sell_in, expected_quality",
    [
        # Normal degradation
        (10, 20, 9, 19),
        (5, 5, 4, 4),
        # Degradation after sell_in date (twice as fast)
        (0, 20, -1, 18),
        (-1, 10, -2, 8),
        # Quality never negative
        (5, 0, 4, 0),
        (0, 1, -1, 0), # Was 1, decreases by 2, clamped to 0
        (0, 0, -1, 0),
    ]
)
def test_normal_item_updates_quality_and_sell_in(
    initial_sell_in, initial_quality, expected_sell_in, expected_quality, default_rules
):
    item = Item("Normal Item", initial_sell_in, initial_quality)
    updater = NormalUpdater(default_rules)

    updater.update(item)

    assert item.sell_in == expected_sell_in
    assert item.quality == expected_quality


